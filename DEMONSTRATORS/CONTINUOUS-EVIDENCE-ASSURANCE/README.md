# Continuous Cryptographic Evidence Assurance

**Global Post-Quantum Security Research — research demonstrator v0.1.0**  
Prepared 4 December 2026 | AI-assisted Thinking Partner construction | Candidate for Founder review, not approved for public release.

**We do not seek followers. We seek contributors to knowledge.**

> Think before you publish. If in doubt, do not disclose.

## Start here

This small offline demonstrator asks whether a recorded change triggers reassessment of the applicability of historical evidence. It does not implement ML-KEM or any other cryptographic primitive, test a real implementation, evaluate a real standard correction, certify security or connect to a network. Every case is fictional. It is an executable educational model supporting Chronicle 01's hypothesis H1 (Global Post-Quantum Security Research, 2026a). All outputs are suggestions for qualified human review, never authorisations.

### Run the experiment

Use Python 3.10 or later (tested here on Python 3.13.5 only). Open a terminal in this directory. No installation of packages, network access, credentials, Docker or administrative privileges is required.

```text
python -B -m unittest -v
python -B demonstrator.py
python -B demonstrator.py --output REPRODUCED-RESULTS.json
```

On Windows use `py -3` in place of `python` if necessary. Compare the last output to `RESULTS.json` with `fc /b RESULTS.json REPRODUCED-RESULTS.json` in Command Prompt or `cmp RESULTS.json REPRODUCED-RESULTS.json` on Linux/macOS. `--output` writes only to the explicitly selected output path; use a new file to preserve the original result. No input files are changed. Only use trusted local synthetic fixtures. This is not a hardened parser for hostile data.

### Files

| File | Purpose |
| --- | --- |
| `demonstrator.py` | Deterministic reference implementation of three illustrative triage rules |
| `SCENARIOS.json` | Fictional claims, dependency graph, flat scope, evidence identifiers and changes |
| `REFERENCE-JUDGMENTS.json` | Separate author-designed expected decisions; not independent ground truth |
| `test_demonstrator.py` | Automated regression tests, including known failures |
| `RESULTS.json` | Original observed output, per-case reasons, confusion tables and input fingerprints |
| `RESEARCH-PROTOCOL.md` | Scientific design, limits, negative findings and proposed independent comparison |
| `RUN-RECORD.md` | Actual execution record, versions and integrity checks |
| `SHA256SUMS.txt` | File fingerprints, excluding itself; integrity checks, not signatures |

## Decision semantics

`REVIEW`: at least one known material scoped change; reassessment is needed. `HOLD`: an unresolved issue (missing provenance, uncertain impact in scope, unknown component or declared incomplete scope) prevents a reliable triage judgment; known review triggers are retained. `NO_TRIGGER`: no trigger was identified **in the supplied records**; this does not establish evidence sufficiency, security, compliance, or that no review is needed in reality. A prior historical observation is never deleted or rewritten by this model.

The graph stores edges from a dependent node to its prerequisites. Each claim has root nodes and a synthetic evidence identity/version. The flat register stores the equivalent explicit dependency scope. The model accepts materiality classifications as inputs, rather than discovering or adjudicating their truth. Unknown components cause HOLD. The broad rule includes all registered components. These are deliberately small rules, not implementations of a full assurance-case method or enterprise risk programme.

## Observed results

| Measure | Graph | Flat | Broad |
| --- | ---: | ---: | ---: |
| Exact agreements, 18 cases | 16 | 16 | 14 |
| Missed escalation | 2 | 2 | 1 |
| Unnecessary escalation | 0 | 0 | 3 |
| REVIEW/HOLD confusion | 0 | 0 | 0 |

All 14 software tests passed. All 16 nominal cases matched both graph and flat reference decisions. Both scoped methods missed both intentionally adversarial cases: S15 (undeclared actual dependency) and S16 (erroneous input materiality). The broad control caught S15 but missed S16. These designed outcomes reveal the limits of this representation and the dependence on input completeness and human judgment; they do not prove any method's field performance. No superiority over the flat register was shown. No reviewer time or total maintenance cost was measured. See the [research protocol](RESEARCH-PROTOCOL.md) for what would constitute meaningful research.

## Contribute intellectually

No coding is required to propose a counterexample, question a reference judgment, identify relevant prior art, or suggest a more credible comparator. After approved public release and appropriate contribution terms, start with the dedicated scientific discussion for Chronicle 01. Formal research contributions should include complete APA 7 references and matching in-text citations. Use synthetic/public, non-sensitive information only. Do not send sensitive material to public Discussions, Issues or pull requests. No individual review is guaranteed. Silence does not constitute agreement or rejection.

## Rights and status

Selective Openness, rights reserved by applicable rights holders by default, publication-specific licensing. No additional reuse licence is granted by this package. The Founder must approve the identified artifacts and rights/permissions for publication and intended reproduction by external participants before inviting external execution or file contributions. No blanket licence, patent grant, affiliation, endorsement, operational guarantee or official knowledge assessment is implied. Independent scientific review, qualified legal review, confidential reporting and formal release approval remain outstanding. This candidate contains no private methodology or private research archive.

## Reference (APA 7)

Global Post-Quantum Security Research. (2026a, December 4). *When cryptographic knowledge changes: The challenge of continuous assurance* (Version 1.3) [Unpublished scientific perspective; author for approval: L. Morozova-Buss]. `CHRONICLES/CONTINUOUS-CRYPTOGRAPHIC-ASSURANCE.md` in supplied repository snapshot.
