#!/usr/bin/env python3
"""Check README links, anchors, markup, placeholders and local paths.

Does not access the network or run commands from the document.
Exit status 0 for no errors, 1 for errors, 2 for invalid input or read failure.
Requires Python 3.9+ with only the standard library.

Example: python3 check_readme.py README.md --root .
"""

import argparse
import difflib
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# GitHub truncates rendered READMEs above 500 KiB.
MAX_BYTES = 500 * 1024
# Limit spelling suggestions.
MAX_HINTS = 3
MARKDOWN = {".md", ".markdown", ".mdown", ".mkd"}

# Whitespace is matched in one place per marker to avoid exponential backtracking.
FENCE = re.compile(r"^[ \t]*(?:(?:>|[-*+][ ]|\d+[.)][ ])[ \t]*)*(`{3,}|~{3,})(.*)$")
ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
SETEXT = re.compile(r"^ {0,3}(=+|-{2,})[ \t]*$")
HTML_HEADING = re.compile(r"<h([1-6])\b[^>]*>(.*?)</h\1\s*>", re.I | re.S)
DEST = r"(<[^<>\n]*>|[^\s()<>]*(?:\([^\s()]*\)[^\s()]*)*)"
TITLE = r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?"
INLINE = re.compile(r"\]\(\s*" + DEST + TITLE + r"\s*\)")
IMAGE = re.compile(r"!\[([^\]]*)\](?=\(|\[)")
REF_DEF = re.compile(r"^ {0,3}\[([^\]^][^\]]*)\]:[ \t]*(<[^>\n]*>|\S+)", re.M)
REF_USE = re.compile(r"\[([^\[\]\n]+)\]\[([^\[\]\n]*)\]")
HTML_TAG = re.compile(r"""<[a-z](?:[^<>"']|"[^"]*"|'[^']*')*>""", re.I)
ATTR = re.compile(r"""\s([^\s"'<>/=]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""")
SRCSET_URL = re.compile(r"[^,\s]\S*")
IMG_TAG = re.compile(r"<img\b[^>]*>", re.I)
ANCHOR = re.compile(r"<[a-z][^<>]*?\s(?:id|name)\s*=\s*[\"']([^\"']+)[\"']", re.I)
# An inline span cannot cross a blank line or a line that starts a comment.
CODE = r"(?<!`)(?P<code>`+)(?!`)(?:(?!\n[ \t]*\n|\n {0,3}<!--).)+?(?<!`)(?P=code)(?!`)"
CODE_SPAN = re.compile(CODE, re.S)
COMMENT_OR_CODE = re.compile(r"<!--.*?-->|" + CODE, re.S)
SCHEME = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//)", re.I)

# Token patterns with length checks to avoid short placeholders.
SECRETS = [
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{50,}"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{32,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{20,}"),
    re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----"),
]
HOME = re.compile(r"(?:/Users/|/home/|[A-Za-z]:\\+Users\\+)([A-Za-z0-9._-]+)")
# Common examples and system accounts.
GENERIC = {
    "user", "username", "you", "me", "name", "yourname", "your-name", "youruser",
    "your-user", "your-username", "your_username", "shared", "runner", "node",
    "app", "ubuntu", "example", "vscode",
}
STUB = re.compile(r"\b(?:TODO|FIXME|TBD|XXX)\b(?=\s*(?::|$|\]|\)))|lorem ipsum", re.M)


def blank(match):
    """Keep newlines so line numbers remain stable."""
    return re.sub(r"[^\n]", " ", match.group(0))


def split_code(text):
    """Return prose, fenced blocks and any unclosed fence location."""
    out, blocks, current = [], [], None
    lines = text.split("\n")
    in_indented_code = False
    previous_nonblank = ""
    previous_line_blank = True

    for number, line in enumerate(lines, 1):
        match = FENCE.match(line)

        if current is None:
            if match and not (match[1][0] == "`" and "`" in match[2]):
                info = match[2].split()
                current = (number, match[1], info[0].lower() if info else "", [])
                out.append("")
                in_indented_code = False
                continue

            nested_list = (
                re.match(r"^ {4,}(?:[-*+]|\d+[.)])[ \t]+", line)
                and re.match(r"^ *[-*+]|^ *\d+[.)]", previous_nonblank)
            )

            if in_indented_code:
                if not line.strip() or (line.startswith(("    ", "\t")) and not nested_list):
                    out.append("")
                    if line.strip():
                        previous_nonblank = line

                    previous_line_blank = not line.strip()
                    continue
                in_indented_code = False

            if (
                line.startswith(("    ", "\t"))
                and previous_line_blank
                and not nested_list
            ):
                in_indented_code = True
                out.append("")
            else:
                out.append(line)

            if line.strip():
                previous_nonblank = line

            previous_line_blank = not line.strip()
            continue

        mark = current[1]
        if match and match[1][0] == mark[0] and len(match[1]) >= len(mark) and not match[2].strip():
            blocks.append((current[0], current[2], current[3]))
            current = None
        else:
            current[3].append(line)
        out.append("")

    return "\n".join(out), blocks, current[0] if current else None


def strip_inline_code(text):
    return CODE_SPAN.sub(blank, text)


def strip_comments(text):
    """Blank HTML comments, but keep comment markers shown as inline code."""
    # Whichever starts first wins, so code can hold markers and comments can hold backticks.
    return COMMENT_OR_CODE.sub(lambda match: match[0] if match["code"] else blank(match), text)


def slug(heading):
    """Approximate a GitHub heading anchor."""
    text = re.sub(r"!\[[^\]]*\](?:\([^)]*\)|\[[^\]]*\])", "", heading)
    text = re.sub(r"\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"(?<!\w)(_{1,3})(\S(?:.*?\S)?)\1(?!\w)", r"\2", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def find_headings(text):
    """Return (line, level, title) tuples from prose."""
    found, lines = [], text.split("\n")
    for index, line in enumerate(lines):
        match = ATX.match(line)
        if match:
            found.append((index + 1, len(match[1]), match[2] or ""))
            continue
        match = SETEXT.match(line)
        if match and index:
            above = lines[index - 1]
            if above.strip() and not ATX.match(above) and not re.match(r"^\s*(?:[-*+>|<]|\d+[.)]\s)", above):
                found.append((index, 1 if match[1][0] == "=" else 2, above.strip()))
    for match in HTML_HEADING.finditer(text):
        found.append((text.count("\n", 0, match.start()) + 1, int(match[1]), match[2]))
    return sorted(found)


def anchors(text):
    seen, result = {}, set()
    for _, _, heading in find_headings(text):
        base = slug(heading)
        name = base
        while name in result:
            seen[base] = seen.get(base, 0) + 1
            name = f"{base}-{seen[base]}"
        result.add(name)
    result.update(value.lower() for value in ANCHOR.findall(strip_inline_code(text)))
    return result


def read_document(path):
    raw = path.read_text(encoding="utf-8-sig", errors="replace").replace("\r\n", "\n")
    # Exclude YAML front matter so its closing delimiter cannot become a heading.
    body = re.sub(r"\A---\n.*?\n---[ \t]*(?=\n|\Z)", blank, raw, flags=re.S)
    prose, blocks, unclosed = split_code(body)
    prose = strip_comments(prose)
    return raw, prose, blocks, unclosed


def exact_case(path, root):
    """Detect case mismatches even on case-insensitive file systems."""
    try:
        parts = path.relative_to(root).parts
    except ValueError:
        return True
    current = root
    for part in parts:
        try:
            if part not in os.listdir(current):
                return False
        except OSError:
            return True
        current = current / part
    return True


class Report:
    def __init__(self):
        self.items = set()

    def error(self, line, message):
        self.items.add((line, "ERROR", message))

    def warn(self, line, message):
        self.items.add((line, "WARNING", message))


def hint(wanted, options):
    """Suggest similar spellings."""
    close = difflib.get_close_matches(wanted, sorted(options), n=MAX_HINTS)
    return f". Did you mean {', '.join(close)}?" if close else ""


def siblings(path):
    try:
        return os.listdir(path.parent)
    except OSError:
        return []


def srcset_urls(value):
    """Yield candidate URLs without their width or density descriptors."""
    pos = 0
    while match := SRCSET_URL.search(value, pos):
        # Internal commas belong to the URL, including those in data URLs.
        url = match[0]
        yield url.rstrip(",")
        pos = match.end()
        if not url.endswith(","):
            comma = value.find(",", pos)
            if comma == -1:
                break
            pos = comma + 1


def check_target(target, line, readme, root, own_anchors, cache, report):
    target = target.strip().strip("<>").replace("&amp;", "&")
    if not target:
        report.error(line, "Empty link")
        return
    if SCHEME.match(target):
        return
    location, _, fragment = target.partition("#")
    location = unquote(location.partition("?")[0])
    fragment = unquote(fragment).lower()
    if not location:
        if fragment and fragment != "top" and fragment.removeprefix("user-content-") not in own_anchors:
            report.error(line, f"Unknown anchor #{fragment}{hint(fragment, own_anchors)}")
        return
    base = root if location.startswith("/") else readme.parent
    path = Path(os.path.normpath(base / location.lstrip("/")))
    if path != root and root not in path.parents:
        report.warn(line, f"Review link outside the project root: {target}")
        return
    if not path.exists():
        report.error(line, f"File not found: {target}{hint(path.name, siblings(path))}")
        return
    if not exact_case(path, root):
        report.error(line, f"Path case mismatch: {target}")
        return
    if fragment and path.is_file() and path.suffix.lower() in MARKDOWN:
        if path not in cache:
            cache[path] = anchors(read_document(path)[1])
        if fragment not in cache[path]:
            report.error(line, f"Missing anchor #{fragment} in {location}{hint(fragment, cache[path])}")


def check(readme, root):
    report = Report()
    size = readme.stat().st_size
    if size > MAX_BYTES:
        report.error(1, f"{size // 1024} KiB exceeds the 500 KiB GitHub display limit")
    raw, prose, blocks, unclosed = read_document(readme)
    if not raw.strip():
        report.error(1, "Empty file")
        return report

    clean = strip_inline_code(prose)

    def line_of(match):
        return clean.count("\n", 0, match.start()) + 1

    if unclosed:
        report.error(unclosed, "Unclosed code fence")

    headings = find_headings(prose)
    titles = [item for item in headings if item[1] == 1]
    if not titles:
        report.warn(1, "Missing top-level heading")
    for line, _, _ in titles[1:]:
        report.warn(line, "Extra top-level heading")
    for previous, item in zip(headings, headings[1:]):
        if item[1] > previous[1] + 1:
            report.warn(item[0], f"Skipped heading level: h{previous[1]} to h{item[1]}")

    raw_lines = raw.split("\n")
    for index, (line, level, text) in enumerate(headings):
        following = headings[index + 1] if index + 1 < len(headings) else None
        if level == 1 or (following and following[1] > level):
            continue
        end = following[0] - 1 if following else len(raw_lines)
        body = [row for row in raw_lines[line:end] if row.strip() and not SETEXT.match(row)]
        if not body and not HTML_HEADING.search(raw_lines[line - 1]):
            report.warn(line, f"Empty section: {text.strip()}")

    own_anchors, cache = anchors(prose), {}
    for match in INLINE.finditer(clean):
        # Paired backslashes escape each other. Only an odd run escapes the closing bracket.
        start = match.start()
        while start > 0 and clean[start - 1] == "\\":
            start -= 1
        if (match.start() - start) % 2:
            continue
        check_target(match[1], line_of(match), readme, root, own_anchors, cache, report)
    for tag in HTML_TAG.finditer(clean):
        for attr in ATTR.finditer(tag[0]):
            name = attr[1].lower()
            if name not in {"href", "src", "srcset"}:
                continue
            value = attr[2] if attr[2] is not None else attr[3]
            targets = srcset_urls(value) if name == "srcset" else (value,)
            line = line_of(tag)
            for target in targets:
                check_target(target, line, readme, root, own_anchors, cache, report)
    defined = set()
    for match in REF_DEF.finditer(clean):
        defined.add(" ".join(match[1].lower().split()))
        check_target(match[2], line_of(match), readme, root, own_anchors, cache, report)
    for match in REF_USE.finditer(clean):
        label = match[2] or match[1]
        if " ".join(label.lower().split()) not in defined:
            report.warn(line_of(match), f"Undefined reference [{label}]")

    for match in IMAGE.finditer(clean):
        if not match[1].strip():
            report.warn(line_of(match), "Image without alt text")
    for match in IMG_TAG.finditer(clean):
        if not re.search(r"\salt\s*=", match[0], re.I):
            report.warn(line_of(match), "Missing alt attribute on img")

    for match in STUB.finditer(clean):
        report.warn(line_of(match), f"Possible placeholder: {match[0]}")

    for number, line in enumerate(raw_lines, 1):
        if any(pattern.search(line) for pattern in SECRETS):
            report.error(number, "Possible secret (value hidden)")
        for match in HOME.finditer(line):
            if match[1].lower() not in GENERIC:
                report.warn(number, f"Possible personal path: {match[0]}")

    for start, language, body in blocks:
        rows = [row.strip() for row in body if row.strip()]
        if language in {"bash", "sh", "shell", "zsh"} and rows and all(r.startswith("$ ") for r in rows):
            report.warn(start, "Remove shell prompt markers so commands can be copied")
    return report


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Check a local README offline")
    parser.add_argument("readme", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."), help="Project root")
    args = parser.parse_args()
    readme, root = args.readme.resolve(), args.root.resolve()
    if not readme.is_file():
        parser.error(f"File not found: {args.readme}")
    if not root.is_dir():
        parser.error(f"Directory not found: {args.root}")
    if root not in readme.parents:
        parser.error("README is outside --root")

    try:
        items = sorted(check(readme, root).items)
    except OSError as problem:
        print(f"Cannot read {problem.filename}: {problem.strerror}", file=sys.stderr)
        return 2
    for line, level, message in items:
        print(f"{args.readme}:{line}: {level}: {message}")
    errors = sum(level == "ERROR" for _, level, _ in items)
    print(f"Errors: {errors}, warnings: {len(items) - errors}. External URLs and commands were not checked.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
