# Global Post-Quantum Security Research

## Chronicle 01 | When Cryptographic Knowledge Changes: The Challenge of Continuous Assurance

**Independent · Institution-neutral · Open to scientific dialogue**

**Prepared:** 4 December 2026  
**Version:** 1.4, post-launch status revision for Founder approval  
**First public availability:** 5 December 2026 (Europe/Paris)  
**Author for approval:** Dr. Ludmila Morozova-Buss, Mathematician · Independent Postdoctoral Researcher, Founder, Global Post-Quantum Security Research  
**Evidence cutoff:** 4 December 2026 (Europe/Paris); selected public primary sources.  
**Article type:** Scientific perspective and research hypothesis  
**Review status:** Publicly accessible scientific perspective prepared with AI assistance; independent human scientific review and experimental validation of the research hypothesis remain outstanding. Public availability does not establish formal approval or rights clearance.  
**Discussion:** [Chronicle 01 | Scientific dialogue (Discussion #2)](https://github.com/Ludmila-Morozova-Buss-PhD/Global-Post-Quantum-Security-Research/discussions/2)  
**Revision history (4 December 2026):** Version 1.2 added the dedicated discussion link. Version 1.3 adds a primary-source-checked NIST standards and transition update and clarifies source-verification limits. The research hypothesis and review status remain unchanged.

**Revision note (5 December 2026):** Version 1.4 records public availability, clarifies publication and review status, and aligns the author description with CONTACT.md. The scientific arguments, hypothesis, evidence cutoff, references and source-verification limitations are unchanged. Public availability does not certify fulfilment of the original pre-release safeguards.

## 1. Origins: the NSA advisory of 2 December 2026

The immediate catalyst for the independent research undertaken on 3–4 December 2026 was the National Security Agency (NSA) Cybersecurity Advisory *Immediate Actions to Push Toward Post-Quantum* (PP-26-4956, version 1.0), published on 2 December 2026. At our evidence cutoff of 4 December, it was the newest entry listed in the [NSA Post-Quantum Cryptography Resource Hub](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/) (National Security Agency [NSA], n.d., 2026a). This advisory and its accompanying announcement motivated the establishment of Global Post-Quantum Security Research on 4 December 2026.

The advisory addresses US National Security Systems (NSS) in particular. Its six action areas, paraphrased from the advisory (NSA, 2026a, pp. 1–4), provide a practical starting point for our independent inquiry:

| Advisory action area | Proposed question for knowledge and evidence research |
| --- | --- |
| Identify current cryptographic dependencies | How reliably can inventory evidence be linked to actual deployments and kept current? |
| Modernise TLS configurations | Which observations establish that the intended protocol and cryptographic configuration are actually in use? |
| Establish quantum-resistant trust infrastructure | What evidence supports readiness across dependent trust services? |
| Modernise credentials, PKI and signing | Which existing assurance claims require reassessment when signing or trust dependencies change? |
| Apply software and firmware upgrades | How can vendor readiness claims be related to exact product revisions and reproducible evidence? |
| Mitigate systems that cannot yet be upgraded and monitor remaining weak cryptography | How should residual exposure, uncertainty and mitigation effectiveness be documented over time? |

These questions are ours, not recommendations attributed to the NSA. The agency's accompanying release stresses urgency, acquisition and upgrade constraints, and cryptographic agility (NSA, 2026b). Its requirements for NSS must not be presented as universal legal obligations for other jurisdictions or sectors. This initiative is independent and claims no NSA affiliation, participation, approval or endorsement.

## 2. International scientific context: developments through 4 December 2026

| Publication or event date | Development and evidentiary significance |
| --- | --- |
| 27 October 2026 | NIST announced the final IR 8547 transition roadmap (Moody et al., 2026; National Institute of Standards and Technology [NIST], 2026a). This predates the December events. |
| 4 November 2026 | The NSA hub lists vendor-oriented PQC questions and a companion quick-reference list (NSA, n.d.). The listing establishes their publication date; it is not an evaluation of individual vendors. |
| 30 November 2026 | Anthropic published four mathematical papers and associated Lean formalisation concerning lattice problems. The Cryptography Incident Review Group (CIRG) assessed the theoretical findings and recommended continued PQC migration (Anthropic, n.d.; Cryptography Incident Review Group, 2026; Cyber Security Agency of Singapore, 2026). |
| 1 December 2026 | The UK National Cyber Security Centre (2026) assessed the new theoretical attack as requiring resources far beyond realistic computing capabilities. |
| 2 December 2026 | The NSA released its immediate-action advisory and announcement (NSA, 2026a, 2026b). Separately, ONCD, NSA and CISA reported disclosures affecting some cryptography currently in use, while assessing that recent AI advances did not pose an immediate, widespread threat to that cryptography (Office of the National Cyber Director et al., 2026). |
| 2 December 2026 | A joint industry statement supported faster adoption of NIST PQC standards. The OpenAI-hosted version names eight companies; the Anthropic-hosted version accessed at our cutoff names nine, including Meta. We record this difference without inferring the timing or reason for the change (Anthropic, 2026; OpenAI, 2026). |
| 3 December 2026 | NIST stated that its confidence in its PQC standards remains intact, encouraged accelerated migration and announced its intention to issue a more aggressive timeline for deprecating quantum-vulnerable cryptography. That future timeline must not be represented as already issued (NIST, 2026b). |
| 3 December 2026 | Cloudflare updated its 1 December article, reporting that its own target for completing the post-quantum transition had moved from 2029 to 2027 (Aumasson et al., 2026). A corporate target is not a verified completion or a universal deadline. |
| 4 December 2026 | France's ANSSI reaffirmed the importance of PQC, hybrid approaches, diverse mathematical foundations and crypto-agility, with a recommendation to migrate sensitive systems by the end of 2030 (Agence nationale de la sécurité des systèmes d'information [ANSSI], 2026). |
| 4 December 2026 | Singapore's CSA reaffirmed its existing migration timelines, recommending earlier completion where feasible and emphasising crypto-agility (Cyber Security Agency of Singapore, 2026). This is a reaffirmation, not a newly shortened deadline. |

### What the evidence does and does not establish

The public lattice research is significant for theoretical cryptanalysis. CIRG assesses that the reported technique, at the standardised ML-KEM and ML-DSA parameters, is less computationally feasible than previously known attacks. NIST's 3 December statement maintains confidence in its PQC standards. Neither source establishes a practical compromise of deployed ML-KEM or ML-DSA (Cryptography Incident Review Group, 2026; NIST, 2026b). The separate US government statement about privately disclosed findings must not be conflated with the public lattice papers; the underlying private findings are not evaluated here (Office of the National Cyber Director et al., 2026).

The documents show convergence on the need to advance migration, but they have different audiences, authority, scope and timelines. Their convergence does not establish that our own proposed research method works. Nor does it justify treating every algorithm, deployment or security property as equivalent. In particular, ML-KEM is a key-encapsulation mechanism, ML-DSA is a module-lattice-based signature scheme, and SLH-DSA is a stateless hash-based signature scheme (NIST, 2024a, 2024b, 2024c).

Our interpretation is that accelerated technological and mathematical change makes the continuing applicability of evidence a timely research question. This is a motivation for inquiry, not a finding of effectiveness.

### NIST standards and transition baseline as of 4 December 2026

The three 2024 FIPS publications remain the core standards issued by NIST through its PQC standardization process. This does not exclude other approved quantum-resistant mechanisms, such as stateful hash-based signatures within their applicable scope (Moody et al., 2026, Table 3). The NIST standardization project identifies Falcon (FIPS 206) as in development and HQC as selected for standardization on 11 March 2025, rather than as an already approved replacement for ML-KEM (NIST, n.d.; Moody et al., 2026, p. 17). In May 2026, nine additional signature candidates advanced to the third round of evaluation; selection for further evaluation is not standardization or implementation approval (Alagic et al., 2026).

The October 2026 final NIST IR 8547 provides the following dated transition baseline. The dates must be understood within their respective policy scope, rather than as universal deadlines for every organisation (Moody et al., 2026, pp. 1–2, 15–17):

| Scope | October 2026 baseline |
| --- | --- |
| Quantum-vulnerable public-key signature and key-establishment schemes listed in IR 8547 | Deprecation after 2030; disallowance under NIST standards and guidelines after 2035. |
| Prioritised US federal systems within the applicable executive and OMB requirements | PQC key establishment by 31 December 2030; PQC digital signatures by 31 December 2031. |
| NIST statement of 3 December 2026 | Confidence in current PQC standards reaffirmed; faster risk-prioritised migration encouraged; a revised deprecation timeline announced as forthcoming, not yet specified in that statement (NIST, 2026b). |

A transition date is a dated policy statement, not an assurance of any particular implementation. Our proposed evidence records should distinguish issued standards, correction notices, developing standards, effective requirements and announced future changes. This distinction is itself relevant to H1, but does not validate it.


## 3. The question beyond migration

The transition to post-quantum cryptography is a challenge not only of selecting and implementing algorithms but also of sustaining the quality of the knowledge on which security decisions depend. A security statement may be accurate for a particular version of an implementation and yet become insufficient for a later version. The historical evidence has not necessarily become false; its applicability must be examined again.

Our opening research question is therefore: **How can we determine whether yesterday's verification evidence remains applicable to tomorrow's cryptographic systems?**

The question is relevant to researchers, engineers, technology vendors, security leaders, regulators, educators and others who must interpret technical evidence. It does not presuppose that current assurance practices are deficient.

## 4. A concrete scientific starting point

NIST (2024b) published FIPS 203 on 13 August 2024, specifying ML-KEM, a module-lattice-based key-encapsulation mechanism with three parameter sets: ML-KEM-512, ML-KEM-768 and ML-KEM-1024. The official publication page includes a planning note dated 17 November 2025 identifying an issue intended for correction in a future revision (NIST, 2024b, planning note).

The existence of a correction notice is not evidence of a cryptographic break, nor does it establish that any particular implementation is defective. This Chronicle does not analyze the contents or security implications of the erratum. It uses the existence of the notice as a public example of why the exact edition and scope of a technical claim matter. The FIPS 204 publication page likewise identifies minor issues intended for correction in a future revision, in its planning note of 31 July 2026 (NIST, 2024a, planning note). The presence of these potential updates must not be confused with publication of a revised standard or proof of a security failure.

NIST's National Cybersecurity Center of Excellence (NCCoE, n.d.) already works on cryptographic discovery, migration, interoperability and related practices. Structured assurance cases also have established representation methods, including the Structured Assurance Case Metamodel (SACM) version 2.3 (Object Management Group [OMG], 2023). These efforts are relevant prior work, not presumed competitors with missing capabilities.

## 5. Our hypothesis

**H1 (proposed):** Explicitly maintaining the relationship between a security claim, its supporting evidence, and the versions and assumptions to which that evidence applies may reduce incorrect judgments about whether the claim remains supported after a change, compared with existing competent documentation and assurance practices, at an acceptable total cost.

**Competing explanation:** Existing practices may already provide equivalent or superior results. Additional documentation may increase maintenance effort without improving decisions. Any improvement may arise simply from better documentation or reviewer training rather than from a distinctive method.

No causal benefit, novelty or operational improvement is established by this Chronicle. The hypothesis may be supported, refined or refuted through future investigation.

## 6. An educational example

Imagine a fictional laboratory that has tested a particular implementation of ML-KEM-768 against a defined set of test inputs. Its report records the implementation version, test set and observed results. Later, the laboratory receives a new implementation revision.

| Question | Appropriate interpretation |
| --- | --- |
| Did the previous test take place? | The historical result remains a record of what was observed, subject to its authenticity. |
| Does it support the new implementation? | Not automatically; the changes and their relevance must be examined. |
| Does a successful test establish all security properties? | No; a result is bounded by the specific tests and conditions. |
| Does a revised standard invalidate all earlier evidence? | Not necessarily; the impact depends on the nature of the revision and the claim. |
| Who determines whether further verification is needed? | A responsible qualified human or team, informed by the evidence and context. |

This is an illustrative scenario, not an actual laboratory report, algorithm test or assessment of any vendor. No real cryptographic inputs, proof results, security findings or deployment information are disclosed.

The essential distinction is between the historical existence of evidence and its present relevance. A version change can warrant a review without proving that the earlier result was wrong. Conversely, an unchanged version identifier cannot by itself establish the continued validity of all assumptions.

## 7. From a hypothesis to scientific investigation

A scientifically meaningful investigation would compare the proposed approach with competent existing practice, including assurance-case and evidence-management approaches. The relevant comparison is not with deliberately incomplete documentation.

Potential measures include missed necessary reassessments, unnecessary reassessments, accuracy of reviewers' conclusions, time spent and the ongoing cost of maintaining evidence. Reviewers should be able to distinguish a material change from an unrelated change. The evaluation must consider alternative explanations, differing expertise, ambiguous cases and negative results. Detailed experimental design, acceptance criteria and independent reviewer arrangements are not established in this Chronicle.

The proposed approach would not replace cryptographic proofs, conformance testing, security evaluation or qualified operational judgment. It would only seek to improve the way the applicability of evidence is understood. If a mature existing method already meets this need, that result would be scientifically useful and should guide subsequent work.

## 8. Episteme, Techne and Phronesis

**Episteme:** What do we actually know, and what evidence supports that knowledge?

**Techne:** What can we demonstrate, reproduce and reassess under specified conditions?

**Phronesis:** What action is justified by the available evidence, limitations and responsibilities?

These three intellectual perspectives are complementary. None eliminates uncertainty. Known uncertainties should be stated, and the possibility of unknown unknowns should remain part of responsible scientific reasoning.

## 9. Invitation to scientific dialogue

We welcome evidence-based comments, counterarguments, relevant prior work and practical experience from researchers, technology vendors and professionals across disciplines. In particular:

- Which existing approaches already address the continuing applicability of cryptographic verification evidence?
- What evidence would support or refute our hypothesis?
- What is the appropriate balance between reassessment accuracy and maintenance cost?
- How can engineers, researchers, educators and decision-makers communicate the boundaries of assurance without creating false confidence?

Original scientific propositions should be framed as hypotheses or provisional research propositions; established facts, demonstrated proofs and documented observations should be distinguished from them. Formal research contributions should include complete APA 7 references and matching in-text citations. Not every comment or discussion will receive an individual response. Silence does not imply agreement, rejection or validation.

## Important notice: public disclosure and individual responsibility

**Think before you publish. If in doubt, do not disclose.**

Do not post highly sensitive or confidential thoughts, unpublished discoveries, proprietary research, restricted information or security-critical details. Participants must determine their authority to disclose material before posting. Public information may be retained by third parties even after deletion. The initiative does not undertake to pre-screen every submission; applicable legal obligations remain unaffected. Read the [Contributor Guidelines](../CONTRIBUTING.md), [Security Policy](../SECURITY.md) and [Licensing and Reuse Policy](../LICENSING.md).

This Chronicle is a publicly accessible scientific perspective and research hypothesis, not security certification, peer-reviewed evidence, a claim of institutional endorsement or operational advice. Its public availability since 5 December 2026 does not establish formal Founder approval of this revision, artifact-specific publication rights clearance or qualified legal review. No additional reuse licence is granted by this revision. See the [Licensing and Reuse Policy](../LICENSING.md) and [Research and Publication Policy](../RESEARCH-AND-PUBLICATION-POLICY.md).

## References (APA 7)

Agence nationale de la sécurité des systèmes d'information. (2026, December 4). *Avis de l'ANSSI sur les avancées permises par l'IA et leur impact sur la cryptographie* [ANSSI assessment of advances enabled by AI and their impact on cryptography]. https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/

Alagic, G., Bros, M., Ciadoux, P., Dang, Q., Dang, T., Kelsey, J., Lichtinger, J., Liu, Y.-K., Miller, C., Moody, D., Peralta, R., Perlner, R., Robinson, A., Silberg, H., Smith-Tone, D., & Waller, N. (2026). *Status report on the second round of the additional digital signature schemes for the NIST post-quantum cryptography standardization process* (NIST IR 8610). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.IR.8610

Anthropic. (n.d.). *Four papers on lattices: A Lean 4 formalization* [Research repository documentation]. GitHub. Retrieved December 4, 2026, from https://github.com/anthropics/formal-math/blob/main/lattices/README.md

Anthropic. (2026, December 2). *Joint statement on transition to post-quantum cryptography* [Industry joint statement, Anthropic-hosted version]. https://www.anthropic.com/news/joint-statement-post-quantum-cryptography

Aumasson, J. P., Galicer, M., Patton, C., & Westerbaan, B. (2026, December 1). *Post-quantum cryptography is still safe* [Updated December 3, 2026]. Cloudflare. https://blog.cloudflare.com/pq-is-still-safe

Cryptography Incident Review Group. (2026, November 30). *Initial assessment of Anthropic's findings on lattice cryptography*. https://cirg.org/statements/1/

Cyber Security Agency of Singapore. (2026, December 4). *Recent post-quantum cryptography research findings emphasise need to accelerate quantum-safe migration* (AD-2026-020). https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-020/

Moody, D., Perlner, R., Regenscheid, A., Robinson, A., & Cooper, D. (2026). *Transition to post-quantum cryptography standards* (NIST IR 8547). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.IR.8547

National Cyber Security Centre. (2026, December 1). *NCSC statement on recent post-quantum cryptography research*. https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research

National Cybersecurity Center of Excellence. (n.d.). *Migration to post-quantum cryptography*. National Institute of Standards and Technology. Retrieved December 4, 2026, from https://www.nccoe.nist.gov/applied-cryptography/migration-to-pqc

National Institute of Standards and Technology. (n.d.). *PQC standardization process*. Computer Security Resource Center. Retrieved December 4, 2026, from https://csrc.nist.gov/pqc-standardization

National Institute of Standards and Technology. (2024a). *Module-lattice-based digital signature standard* (FIPS 204). https://doi.org/10.6028/NIST.FIPS.204

National Institute of Standards and Technology. (2024b). *Module-lattice-based key-encapsulation mechanism standard* (FIPS 203). https://doi.org/10.6028/NIST.FIPS.203

National Institute of Standards and Technology. (2024c). *Stateless hash-based digital signature standard* (FIPS 205). https://doi.org/10.6028/NIST.FIPS.205

National Institute of Standards and Technology. (2026a, October 27). *Transition to PQC standards | NIST IR 8547*. https://csrc.nist.gov/News/2026/transition-to-pqc-standards-nist-ir-8547

National Institute of Standards and Technology. (2026b, December 3). *NIST statement on implications of recent research on cryptographic security*. https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security

National Security Agency. (n.d.). *Post-quantum cryptography resource hub*. Retrieved December 4, 2026, from https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/

National Security Agency. (2026a, December). *Immediate actions to push toward post-quantum* (Cybersecurity Advisory PP-26-4956, Version 1.0). https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF

National Security Agency. (2026b, December 2). *NSA advises immediate transition to post-quantum cryptography to protect national security systems* [Press release]. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/

Object Management Group. (2023). *Structured assurance case metamodel* (Version 2.3). https://www.omg.org/spec/SACM/2.3/About-SACM

Office of the National Cyber Director, National Security Agency, & Cybersecurity and Infrastructure Security Agency. (2026, December 2). *Joint statement on recent advances in cryptographic and cybersecurity capabilities* [Joint statement]. https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/

OpenAI. (2026, December 2). *Joint statement on transition to post-quantum cryptography* [Industry joint statement, OpenAI-hosted version]. https://openai.com/index/joint-statement-post-quantum-cryptography/

## Source verification and continuing research

The NSA hub and accompanying press release were accessed on 4 December 2026. The original defence-hosted PDF link was listed but could not be retrieved directly in this review; the advisory's action sections (pp. 1–4) were examined using the [American Hospital Association-hosted copy](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf). No byte-for-byte comparison with the official PDF was possible. The hub's listing establishes the release date of 2 December, whereas the advisory itself identifies December 2026 and version 1.0. The November vendor documents are cited through the hub listing only. The final IR 8547 publication announcement, official report introduction and transition tables (pp. 1–2, 15–17) were checked for this revision; this is not a full technical audit. The NIST standardization project and the IR 8610 abstract and publication record were checked for the status of candidate algorithms. The FIPS 203 and FIPS 204 publication pages and dated planning notes were checked: https://csrc.nist.gov/pubs/fips/203/final and https://csrc.nist.gov/pubs/fips/204/final. Their errata spreadsheets were not independently evaluated. The official NSA advisory PDF was retried and remained inaccessible through the retrieval service; no original-file authentication is claimed. The public mathematical papers and Lean proofs have not been independently executed or verified here. The two industry statement versions were compared as accessible at the cutoff; their differing lists should not be silently harmonised. The references to NCCoE and SACM identify relevant existing programmes and standards, not an exhaustive technical comparison.

For subsequent Chronicles, record the evidence cutoff, publication and revision dates, source identity, document status and direct source links. Prefer original research, standards and official statements; distinguish reported results from reproduced results and future targets from completed work. Use complete APA 7 references and matching in-text citations. Revisit affected claims when sources change, preserve prior versions and document substantive corrections. The selection above is a dated, relevant international evidence baseline, not a claim of exhaustive global coverage.


