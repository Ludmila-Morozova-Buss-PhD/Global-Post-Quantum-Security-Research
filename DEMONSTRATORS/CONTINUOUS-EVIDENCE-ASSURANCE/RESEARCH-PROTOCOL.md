# Research protocol — from demonstrator to independent investigation

**Version 0.1.0 | Prepared 4 December 2026 | Prospective proposal, not preregistered**

## 1. Research question and H1

Chronicle 01 asks how prior verification evidence can remain applicable to later cryptographic systems. Its proposed H1 is: “Explicitly maintaining the relationship between a security claim, its supporting evidence, and the versions and assumptions to which that evidence applies may reduce incorrect judgments about whether the claim remains supported after a change, compared with existing competent documentation and assurance practices, at an acceptable total cost” (Global Post-Quantum Security Research, 2026a, sec. 5). The competing explanation includes equivalence or superiority of existing practices, documentation burden and training effects. This demonstrator addresses only triage of preclassified changes. It does not resolve H1. Preserve original evidence and its scope even when a new claim is not supported.

## 2. Design and mathematical representation

Let V be the recorded components, G a directed acyclic dependency graph with edges dependent → prerequisite, and R(c) the root nodes of claim c. Let D(c) be the reflexive transitive closure of R(c) in G. Each recorded change is a pair (v, k) where k ∈ {material, nonmaterial, unknown}. Each claim has a separately identified historical evidence record. Let P denote unresolved provenance or declared incomplete scope, U the presence of an unregistered component or unknown change within D(c), and M the presence of a material change within D(c). Output HOLD if P or U; otherwise REVIEW if M; otherwise NO_TRIGGER. Preserve reasons independently of the output. This priority is a design convention, not a normative security rule. Cycles, dangling dependencies, repeated changes and mismatched reference sets are rejected in the bounded fixtures. Completeness and materiality are external assumptions. The code does not infer a real-world change classification, compare actual standard texts or model alternative evidence paths, versions as temporal objects, invalidation of edges, cross-claim argument logic, evidence revocation, conflict resolution or dynamic graph maintenance.

Comparators use the same cases and reference labels: (a) graph-derived scope; (b) manually enumerated flat scope, equivalent to the recorded graph; (c) broad scope over all registered components, a deliberately simple illustrative control, NOT a competent assurance-case implementation. The graph and flat representations use equivalent recorded information, not equivalent authoring or maintenance costs. Their equality here is unsurprising and should not be portrayed as a surprising discovery. Since the flat scopes were authored by the same instrument, this is not a controlled comparison of independent teams. The synthetic expected judgments are written separately and are not passed into the prediction function, but were designed alongside the algorithm and are not independent or blinded. S15 and S16 intentionally provide incomplete or incorrect recorded inputs relative to the reference world. Their reference judgments describe the known hypothetical reality, not information available to the algorithms.

## 3. Fixture coverage and actual outcomes

S01 implementation change; S02 transitive runtime change; S03 unrelated documentation; S04 nonmaterial correction; S05 unresolved correction; S06 missing provenance; S07 trust-policy change; S08 unrelated implementation change; S09 no change; S10 combined relevant/unrelated changes; S11 relevant unknown plus known trigger; S12 unregistered component; S13 declared incomplete scope; S14 unrelated unknown change; S15 hidden actual prerequisite; S16 misclassified material change; S17 missing provenance plus known change; S18 nonmaterial trust-policy change. All cases are fictional. S15–S16 are challenge cases, not samples from a representative distribution.

Metrics: exact three-state agreement; missed escalation (expected REVIEW/HOLD, predicted NO_TRIGGER); unnecessary escalation (expected NO_TRIGGER, predicted REVIEW/HOLD); REVIEW/HOLD confusion; and full confusion matrices. In-domain graph/flat: 16/16 agreements; challenge graph/flat: 0/2. Broad: 13/16 nominal and 1/2 challenge agreements. The full data and outputs are supplied. Do not optimize the algorithm against these same fixtures and label a rerun independent confirmation. Keep negative outcomes and version changes. No field prevalence, confidence intervals, effect size, statistical significance, security guarantee or cost-effectiveness claims follow. A test that confirms a known failure is a regression success, not evidence that the underlying failure has been resolved.

## 4. Prior work and comparison strategy

Existing work includes the NCCoE migration project, which addresses cryptographic discovery, inventory and migration practices (National Cybersecurity Center of Excellence, n.d.), and SACM 2.3, a formal structured assurance-case metamodel (Object Management Group, 2023). The OMG catalog also lists a later beta; scope future comparison to explicitly identified versions, not an unspecified current standard. These sources identify comparison families, not proof of novelty or technical capability gaps. Conduct a documented review of assurance-case maintenance, change-impact analysis, requirements traceability, provenance, dependency inventories and crypto-agility methods. Choose credible mature comparators with qualified practitioners and preserve source editions, inclusion/exclusion criteria and conflicting evidence. This miniature flat register is not such a comparator. Do not assert that a graph representation is a novel contribution without a rigorous prior-art examination.

## 5. Proposed independent study — not executed

- **Stage A: independent challenge.** Give a qualified human reviewer the scenarios, source and claim before sharing our interpretation where practicable. Ask reviewers to devise new synthetic cases, critique the decision semantics, assess missing dependencies, alternative evidence, unknown scope and combined changes. Distinguish shared-input errors from method failures. Preserve independent reasoning and unresolved disagreements. An AI critique can assist but is not independent human validation.
- **Stage B: freeze a study protocol.** Select an established competent comparator, document implementations, equivalent inputs, resources, training and decision authority. Consider an equivalent improved-documentation control. Define target population/tasks and time horizon. Freeze fixtures, metrics, expected trade-offs, exclusion rules, analysis plan and stop rules with independent review before testing. No claims of preregistration are made here.
- **Stage C: build independently adjudicated judgments.** Recruit qualified reviewers with conflict disclosures; use separate judgments and a predefined reconciliation mechanism; retain uncertainty and label disagreements. Separate fixture authors from evaluators where feasible. Include held-out cases with material, unrelated, ambiguous and adversarial changes. Avoid leakage from labels or training cases. Secure any human-participant approvals and consent before recruiting or collecting data.
- **Stage D: compare.** Counterbalance tasks or randomise allocation to reduce learning effects. Keep outcome adjudicators blinded to method where feasible. Measure missed and unnecessary reassessments, three-state accuracy, uncertainty calibration, reviewer time, onboarding, authoring, maintenance and total cost. Report participant/task variation and uncertainty; estimate sample requirements from pilot evidence, not the current 18 authored fixtures.
- **Stage E: acceptance and falsification.** Agree a minimum meaningful improvement, a maximum tolerable missed-escalation rate and a total-cost boundary with domain stakeholders BEFORE comparison. Use safety-relevant errors as a distinct outcome, not solely accuracy. No numeric thresholds are asserted yet. If established practice is equivalent or superior within uncertainty and cost, revise or abandon the proposed intervention. Report negative or inconclusive findings without suppressing them.
- **Stage F: reproduction and replication.** Preserve exact version identifiers, input hashes, environment and outputs; independently reproduce the same computation; separately test new cases and data. Distinguish these activities as in National Academies of Sciences, Engineering, and Medicine (2019). No production data or cryptographic testing is required for this first stage.

## 6. Proposed System of Systems interface

| Independent function | Input | Output and boundary |
| --- | --- | --- |
| Scientific knowledge | Published sources and stated questions | Versioned research claims and evidence; no unsupported status upgrade |
| Evidence management | Scoped records, assumptions and change observations | Traceable inputs; unresolved information remains visible |
| Experimental capability | Frozen inputs and protocol | Results, test logs and negative findings; no release authority |
| Independent challenge | Evidence and methods | Critique, counterexamples and dissent; not subordinate to result authors |
| Responsible governance | Evidence, rights, disclosure and safety checks | Human approval, restriction or refusal; no automated security certification |
| Education and dialogue | Approved scientific outcomes | Accessible questions and learning opportunities; no automatic endorsements |

This is a proposed architecture, not evidence of an operational SoS. Systems of systems require constituent operational and managerial independence (SEBoK, n.d.). The present package is one component of an envisioned capability. Integration should exchange bounded, provenance-bearing artifacts rather than consolidate private repositories or grant common authority. The Founder's decisions govern initiative publication, not independent researchers' conclusions or other organisations.

## 7. Research integrity and participation

Follow the initiative's research and publication policy (Global Post-Quantum Security Research, 2026b). Disclose AI assistance and self-review limitations. Keep contributor attribution, rights and consent separate from sponsorship. No code, data or sensitive methods from private projects are included. External contributions and licensing require separate clearance. Episteme: distinguish known results and unknowns. Techne: make computations inspectable. Phronesis: reserve consequential judgment for humans. 

## References (APA 7)

Global Post-Quantum Security Research. (2026a, December 4). *When cryptographic knowledge changes: The challenge of continuous assurance* (Version 1.3) [Unpublished scientific perspective; author for approval: L. Morozova-Buss]. `CHRONICLES/CONTINUOUS-CRYPTOGRAPHIC-ASSURANCE.md` in supplied repository snapshot.

Global Post-Quantum Security Research. (2026b, December 4). *Scientific research and publication policy* (Version 1.0) [Unpublished policy draft]. `RESEARCH-AND-PUBLICATION-POLICY.md` in supplied repository snapshot.

National Academies of Sciences, Engineering, and Medicine. (2019). *Reproducibility and replicability in science*. The National Academies Press. https://doi.org/10.17226/25303

National Cybersecurity Center of Excellence. (n.d.). *Migration to post-quantum cryptography*. National Institute of Standards and Technology. Retrieved December 4, 2026, from https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc

Object Management Group. (2023). *Structured assurance case metamodel* (Version 2.3). https://www.omg.org/spec/SACM/2.3

SEBoK. (n.d.). *System of systems (SoS) (glossary)*. Retrieved December 4, 2026, from https://sebokwiki.org/wiki/System_of_Systems_%28SoS%29_%28glossary%29

Source verification: NCCoE project page, OMG specification landing page/catalog and SEBoK glossary were checked for this proposal. No complete implementation of these standards was analysed; the NASEM reference is retained from the supplied research policy. The Chronicle's dated cryptographic claims are not independently revalidated or needed to run the synthetic program.
