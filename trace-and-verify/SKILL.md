---
name: "trace-and-verify"
description: "Checks whether claims are proven by tracing each one to its primary source, peer review and independent replication. Use for reviewing reports, papers, benchmarks or statistics, or when asked if something is proven."
---

# Trace and verify

Judge a claim by what its sources show, not by how confident, popular or well formatted it is. Memory is a lead to a source, never the source.

Scale the work to the question. One claim needs a short answer. For a report, copy this checklist:

```
- [ ] 1. List the claims that matter and the user's criteria
- [ ] 2. Open the primary source of each claim
- [ ] 3. Check publication status
- [ ] 4. Search for replication and for contrary results
- [ ] 5. Compare the claim with what was measured
- [ ] 6. Assign a status and report
```

## 1. Choose the claims

Start with the claims that carry the conclusion, then those that sound absolute: "proven", "the only study", "nobody has shown", "always". If there are too many to check, say which were checked and which were not.

Apply the user's own criteria when given, such as excluding preprints. They replace the defaults below.

## 2. Open the primary source

Find the paper, dataset or official report itself. A news item, blog or search snippet only points to it. Record how much was read: full text, abstract or a summary. Do not say that a paper omits something unless the relevant parts of it were read.

If the source cannot be opened, the status is "unknown", not "false".

## 3. Check publication status

Look up the venue in the proceedings, the journal page or an index such as DBLP or Crossref. Common traps:

- A preprint may have been published since, sometimes with different numbers. Use the published version.
- Workshop papers, companion volumes, posters from student competitions and extended abstracts usually get lighter review than the main track. Name the track.
- A similar title by the same author can be a different work.
- Peer review shows that experts examined the work, not that the result is true.

## 4. Search for replication and contrary results

Replication means that a different group measured the same effect again. These do not count: other teams adopting the method, citations, a repeat by the same authors, or several articles about one study.

Search for failures and criticism as actively as for support. To check "the only" or "there is no", look for a counterexample. If none turns up, write "none found" and where the search was done.

Note who ran the study and who gains from the result. A vendor's own measurement is weaker evidence, not automatically wrong.

## 5. Compare the claim with the measurement

- **Numbers:** do they match the source, including the unit, the baseline and the direction?
- **Size:** is "up to X" presented as a typical effect? Is there an interval, and does it include zero?
- **Scope:** which people, tasks, models and dates were tested? Does the claim go beyond them?
- **Measure:** does the metric stand for what is claimed? Passing a benchmark is not the same as productivity.
- **Design:** was there a control group or baseline? A description of failures does not show what causes them.
- **Consistency:** does the document contradict itself elsewhere?

## 6. Assign a status

| Status | Use when |
|---|---|
| Proven | peer-reviewed, independently replicated, and the claim stays within what was tested |
| Reviewed, not replicated | peer-reviewed, no independent repeat found |
| Preliminary | preprint, workshop or vendor measurement |
| Mixed | credible sources disagree |
| Refuted | stronger evidence contradicts the claim |
| Opinion | a judgment with no measurement behind it |
| Unknown | the source is missing or could not be checked |

When a claim is broader than its evidence, do not only lower the status. Give the wording that the evidence does support.

"Not proven" is not "does not work". Say which one is meant.

## Report

Answer in the user's language and lead with the verdict. For several claims, use this table:

```
| Claim | Source and venue | Replicated by | Status | What to fix |
```

Link every source that was opened. After the table, state what was not checked and which parts were read only as an abstract or summary. Label personal judgment as opinion. If an earlier statement of yours turns out wrong, correct it openly.

## Examples

**Adoption mistaken for replication**

Claim: "The method is proven, five popular tools use it."

```
Status: reviewed, not replicated. The tools adopted the method, but none measured its effect again.
Supported wording: "one peer-reviewed study found a gain; no independent repeat was found".
```

**Absolute claim**

Claim: "This is the only randomized trial on the topic."

```
Status: refuted, if a search finds another trial. Name it and say whether it points the same way.
If none is found: "no other trial found in <where the search was done>".
```