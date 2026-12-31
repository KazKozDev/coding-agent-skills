# GitHub publishing details

Check the linked documentation when a platform rule affects a decision.

## Which README appears

GitHub looks in `.github/`, the root, then `docs/`. Check for a file that takes priority over the one you plan to edit. GitHub truncates rendered content beyond 500 KiB. Choose length by usefulness.

## About and discovery

Use the terms readers search for in the repository name, description, and topics. Searching the README explicitly uses `in:readme`.

- Match the description to the opening sentence.
- Suggest up to 20 relevant topics using lowercase letters, digits, and hyphens.
- For social previews, use PNG, JPG, or GIF under 1 MB, ideally 1280 × 640.

## Links and headings

Prefer relative paths within a repository. A leading slash starts at the repository root. Check images and links separately on npm or PyPI if needed, using absolute URLs where appropriate.

GitHub usually lowercases headings, replaces spaces with hyphens, removes punctuation, and numbers duplicates with suffixes like `-1` and `-2`. Non-Latin letters can remain. Check the rendered anchor for unusual headings. Keep an old anchor such as `<a id="old-name"></a>` when renaming a linked section.

GitHub offers a built-in outline. Add a manual contents list when readers need one elsewhere or a project standard requires it.

## Images

Describe the useful detail in the image. For example, show a dark variant when available.

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/dark.png">
  <img src="docs/light.png" alt="Task list filtered by project">
</picture>
```

Include a text description of the action shown in a GIF.

## Profiles

A personal profile uses a public repository matching the username and a root README.md. An organization uses `profile/README.md` in its public `.github` repository. A members-only profile uses the same path in `.github-private`, which must have private visibility. Internal visibility does not work.

## Standard Readme

Follow this library-oriented format when requested or already adopted by the project. Preserve section order.

| Section | Requirement |
|---|---|
| Title | Required |
| Banner, badges | Optional |
| Short description | Required, under 120 characters, matching GitHub and package metadata |
| Long description | Optional |
| Table of contents | Optional under 100 lines, otherwise required |
| Security, background | Optional |
| Install, usage | Required except for documentation repositories |
| Extra sections, API, maintainers, thanks | Optional |
| Contributing | Required |
| License | Required and last. Flag missing license information for the owner. |

## Sources

- [GitHub READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Repository search](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)
- [Organization profiles](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile)
- [Standard Readme specification](https://github.com/RichardLitt/standard-readme/blob/main/spec.md)
