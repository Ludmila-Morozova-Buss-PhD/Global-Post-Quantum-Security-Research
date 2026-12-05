# Global Post-Quantum Security Research

## Security and Responsible Disclosure Policy

**Independent · Institution-neutral · Open to scientific dialogue**

Founding policy proposal: 4 December 2026  
Version: 1.2, post-launch revision for Founder approval  
Revision date: 5 December 2026 — public-release status and observed security settings reconciled  
Scope: this initiative's repository, research artifacts, publications and associated community activities.

## 1. Purpose

We welcome responsible security research, scientific criticism and good-faith reporting of potential vulnerabilities. Our mission is to advance knowledge of the post-quantum world while protecting people, research integrity, intellectual property and information security.

Scientific openness does not require the uncontrolled disclosure of sensitive information. Equally, a challenge to a scientific claim is not, merely by being critical, a security incident or misconduct. This policy complements the [Research and Publication Policy](RESEARCH-AND-PUBLICATION-POLICY.md), [Contributor Guidelines](CONTRIBUTING.md), [Code of Conduct](CODE_OF_CONDUCT.md) and [Intellectual Property Policy](INTELLECTUAL-PROPERTY-POLICY.md).

GitHub provides mechanisms for coordinated vulnerability disclosure and private reporting (GitHub, n.d.-b, n.d.-c). Our proposed procedures adapt these mechanisms to an independent scientific and educational initiative, not a commercial security support service.

### Important Notice — Public Disclosure and Individual Responsibility

> **Think before you publish. If in doubt, do not disclose.**

Global Post-Quantum Security Research strongly discourages the public disclosure of highly sensitive, confidential, proprietary, unpublished, restricted or security-critical information, including sensitive scientific hypotheses, research ideas and technological discoveries. Material intended to remain confidential must not be submitted through public channels. This initiative is not a confidential research environment, a secure communications channel or an intellectual property deposit.

Contributors must independently determine whether their submissions are appropriate for public disclosure and whether they possess the necessary authority and permissions to publish them. This responsibility applies equally to researchers, community members, maintainers, technology vendors, partners and sponsors, and extends to comments, discussions, hypotheses, research proposals, documents, software, attachments, pull requests, commit messages and linked material.

Before posting, consider professional confidentiality, trade secrets, patent and publication plans, contractual obligations, personal data, classification and export-control restrictions, and security-sensitive information. Do not publish material prohibited by law or by applicable confidentiality obligations. If there is uncertainty, withhold the sensitive details and seek appropriate advice or a verified, authorised non-public route. A private GitHub repository, direct message or private vulnerability report is not automatically suitable for all classes of sensitive information.

The initiative does not undertake to pre-screen every submission for confidentiality, intellectual property protection, security implications or compliance with a contributor's professional and contractual obligations. To the extent permitted by applicable law, the initiative and its maintainers do not assume responsibility for the consequences of a contributor's voluntary, inadvertent, negligent or unauthorised public disclosure merely because it was submitted to this repository. GitHub's own terms separately assign responsibility for user-generated content and the rights needed to publish it (GitHub, 2026, Sections D.1, D.3 and D.5).

Publicly disclosed information may be copied, downloaded, indexed, archived or retained by third parties. Subsequent editing or deletion cannot guarantee complete removal; copies in Git history, clones and forks may persist (GitHub, n.d.-e). A contributor who discovers an unintended disclosure should promptly use an appropriate non-public reporting route, without repeating the sensitive material. Where appropriate, revoke or rotate exposed credentials immediately. Do not rely on a maintainer response as the sole means of mitigating an exposure.

Nothing in this policy excludes duties or liability that cannot lawfully be excluded, including any applicable privacy, security, moderation or data protection obligations, or prevents legitimate requests for removal of unlawfully disclosed information. The initiative may take proportionate action in accordance with its Code of Conduct and applicable law. Scientific disagreement and non-sensitive hypotheses remain welcome; confidentiality safeguards do not justify suppressing legitimate scientific criticism.

**Scientific openness requires individual responsibility, professional judgment and intellectual maturity.**

## 2. Scope and research status

| Material or system | Treatment |
| --- | --- |
| Initiative-authored research artifacts and demonstrators | Potential security defects may be reported under this policy. Identify the exact artifact and revision. |
| Scientific publications, standards analysis and educational examples | Scientific errors are handled through the research and correction process unless disclosure presents a concrete security or privacy risk. |
| Earlier versions and historical research | Identify the affected version. Historical preservation does not imply continued maintenance or security support. |
| Third-party products, libraries, standards and services | Follow the responsible disclosure procedure of the relevant owner or maintainer. Coordinate where our artifacts are also affected. |
| GitHub platform and infrastructure | Use GitHub's applicable reporting channels. This initiative cannot authorize testing of GitHub infrastructure. |
| Private research, external institutions and systems | Outside the authorization of this policy. Do not access or test without separate lawful permission. |

No production-supported software version or security maintenance period is declared at foundation. Future releases must identify their support status separately. Research prototypes are not certified cryptographic products. Publication, a successful regression test or a formal proof within a stated model does not establish unconditional security or suitability for production deployment.

## 3. Choose the appropriate reporting channel

| Concern | Channel |
| --- | --- |
| Scientific hypothesis, alternative interpretation or theoretical counterargument without sensitive details | [Scientific Dialogue](https://github.com/Ludmila-Morozova-Buss-PhD/Global-Post-Quantum-Security-Research/discussions/categories/scientific-dialogue) |
| Non-sensitive criticism or correction of a Chronicle | Its corresponding [Chronicles](https://github.com/Ludmila-Morozova-Buss-PhD/Global-Post-Quantum-Security-Research/discussions/categories/chronicles) discussion |
| Non-sensitive bug, documentation error or reproducible defect | Issues, subject to applicable submission terms |
| Undisclosed vulnerability in an initiative artifact | [Private vulnerability reporting](https://github.com/Ludmila-Morozova-Buss-PhD/Global-Post-Quantum-Security-Research/security/advisories), enabled; see Section 4 |
| Suspected exposure of credentials, private data or confidential research | A verified non-public reporting channel; do not reproduce the exposed material in public |
| Harassment, threats, privacy concerns or other sensitive community matters | GitHub's abuse reporting mechanisms where appropriate; a separate verified confidential community reporting route remains outstanding |
| Third-party vulnerability | The affected third party's official security contact or appropriate disclosure coordinator |

If a scientific finding also exposes a concrete, undisclosed vulnerability, use a confidential route first for the sensitive details. The scientific question may subsequently be discussed in an appropriately reviewed form. Do not use a security classification to suppress legitimate scientific disagreement.

## 4. Private vulnerability reporting

**Public-release status (5 December 2026):** this repository is public. Private vulnerability reporting is enabled, as confirmed in the repository owner’s settings. External submission functionality and notification delivery have not yet been tested. A separate verified confidential community reporting route remains outstanding.

GitHub permits owners and administrators of public repositories to enable private vulnerability reporting (GitHub, n.d.-c). For suspected vulnerabilities affecting initiative artifacts, use the repository's [Security advisories page](https://github.com/Ludmila-Morozova-Buss-PhD/Global-Post-Quantum-Security-Research/security/advisories) and select **Report a vulnerability**, if displayed. The resulting report is handled through GitHub's restricted reporting workflow rather than a public Issue (GitHub, n.d.-d).

If the reporting option is absent, do not post the vulnerability details publicly. Request a preferred security contact using a non-sensitive message, if an appropriate contact route is available. If no suitable project route is available, consider an appropriate independent vulnerability disclosure coordinator for assistance. Do not send sensitive material to an unverified recipient.

The previously stated pre-launch requirement for a separate verified confidential reporting contact for sensitive community and privacy concerns was not fulfilled at public release and remains outstanding. For such concerns, use applicable platform reporting routes or request an appropriate route through a non-sensitive initial professional enquiry as described in [CONTACT.md](CONTACT.md). Do not transmit sensitive details until an appropriate route has been verified. GitHub's private vulnerability reporting is intended for vulnerabilities; it is not a general confidential complaints mailbox. GitHub also provides mechanisms for reporting abuse or spam to the platform (GitHub, n.d.-f).

Do not include credentials, personal information, unpublished third-party research or sensitive technical details in public Issues, Discussions, pull requests, commit messages or attachments.

## 5. Preparing a responsible report

Provide information proportionate to the issue and only through an appropriate channel:

- A concise description of the suspected defect and its potential impact.
- The affected artifact, version, commit identifier and relevant environment or assumptions.
- The observed behaviour and expected behaviour, with minimal, safely reproducible evidence where available.
- The distinction between confirmed observations, inferred consequences and untested hypotheses.
- Any relevant standards, revisions, prior work and known limitations.
- A suggested mitigation or correction, if available, without requiring the reporter to develop a fix.
- A preferred contact method and attribution preference, if the reporter wishes to provide them.

Use synthetic or otherwise authorised data and isolated local environments whenever practical. Do not include live credentials or unnecessary personal information. Reports need not contain a complete exploit, a formal research paper or a bibliography to be considered. Formal scientific publications arising from the work remain subject to the APA 7 and evidence requirements of the Contributor Guidelines.

## 6. Responsible research boundaries

This policy welcomes good-faith reporting but is not blanket authorization for penetration testing, access to systems, or interference with services. Work only with materials and environments you are legally authorized to examine. Where additional permission is needed, obtain it before proceeding.

Do not access other people's data, impersonate users, disrupt services, perform social engineering, bypass access controls or extend testing to third-party infrastructure without appropriate authorization. If sensitive data is encountered inadvertently, stop the relevant activity, avoid copying or sharing the data, and seek an appropriate confidential reporting route.

No legal safe-harbour agreement, immunity, waiver of third-party rights or bug bounty is established by this document. The initiative does not promise payment for vulnerability reports. Sponsorship and partnership proposals are handled independently under the Contributor Guidelines and Intellectual Property Policy; funding does not purchase security conclusions, preferential treatment or confidentiality exemptions.

## 7. Human review and coordinated disclosure

The Founder and designated human maintainers are responsible for the handling of reports within the initiative's scope. The intended process is:

1. Receive and protect the report using the designated channel.
2. Assess scope, affected versions, potential impact, urgency and evidence limitations; seek specialist assistance where necessary.
3. Where feasible, verify safely and document the distinction between reported, reproduced and unresolved findings.
4. Determine proportionate corrective action, including a revision, warning, withdrawal, referral or no change where justified.
5. Coordinate disclosure with affected parties where appropriate, considering user safety, applicable obligations and the availability of mitigation.
6. Record the outcome and publish an appropriately scoped correction or advisory when safe and warranted. Offer suitable recognition to reporters who wish to be credited.

This approach is informed by coordinated disclosure practices (GitHub, n.d.-b). No fixed disclosure deadline, continuous monitoring service, guaranteed individual acknowledgement or guaranteed remediation is established. We aim to prioritize credible and urgent security reports within our actual capacity. Where capacity or expertise is insufficient, referral or external coordination may be appropriate. Reporters should not treat silence as confirmation, rejection, remediation or proof that a report has been reviewed. The absence of a reply is not a reason to expose sensitive details publicly.

Unknown unknowns remain a fundamental limitation of security research. A report, a passing test or a negative finding cannot establish the absence of all vulnerabilities. Reassessment may be necessary when standards, implementations, assumptions or evidence change.

## 8. Protection of research and information

Maintain appropriate access controls, strong authentication, least privilege and secure handling of credentials. Review account access, dependencies and applicable security features proportionately to the repository's content and risk. Keep confidential research and proprietary methods outside the public repository and its entire Git history.

Use restricted records for sensitive reports, limit access to those with a legitimate need, and establish appropriate retention and deletion arrangements. Do not promise absolute confidentiality or anonymity beyond the capabilities of the applicable channels and legal obligations. Public records should describe outcomes without unnecessarily revealing sensitive evidence, identities or private correspondence.

Maintain versioned evidence, traceable corrections and appropriate integrity checks for research artifacts. A cryptographic digest can assist in verifying artifact identity against a trusted reference; it does not by itself establish mathematical correctness, authorship, confidentiality or resistance to quantum attacks. Repository hash selection is not a guarantee of end-to-end post-quantum security.

AI assistance does not confer authority to approve disclosures, validate a vulnerability or make security decisions. Human maintainers remain responsible for review, disclosure and corrective action. Do not transmit confidential reports or protected data to external AI services without appropriate authorization and safeguards.

## 9. Public-release status and maintenance requirements

The repository became public on 5 December 2026. A review of the supplied repository snapshot and textual commit patches was performed before release; it was not exhaustive and does not establish legal clearance or the absence of all sensitive information. The previously stated pre-launch safeguards are not deemed fulfilled merely because publication has occurred. Founder approval of this revision, applicable legal and rights clearance, confidential community reporting arrangements, and notification and report-handling verification remain outstanding. Review discussions, attachments, historical material, account access and applicable protections for any remaining risks.

The following configuration was observed in the repository owner’s settings on 5 December 2026. These observations record enabled controls, not evidence of comprehensive security or successful end-to-end testing.

| Control | Observed status |
| --- | --- |
| Private vulnerability reporting | Enabled |
| Dependency graph | Enabled |
| Dependabot alerts | Enabled |
| Malware alerts | Enabled |
| Secret Protection | Enabled |
| Push protection | Enabled |
| GitHub Actions | Disabled |
| Code scanning through GitHub Actions | Unavailable while Actions is disabled |
| AI Scan options | Disabled |
| Dependabot automatic security and grouped updates | Disabled |
| Agentic autofix | Disabled |

Confirm the Security advisories page and reporting option from an appropriate external account, and verify notification and access arrangements without submitting fabricated vulnerability claims. Recheck repository protection rules following the visibility change. If the reporting feature is unavailable to a reporter, follow the fallback in Section 4. Do not solicit sensitive submissions through unverified routes. Secret scanning and push protection cover supported patterns and cannot guarantee detection of every secret. Historical personal email metadata is not removed by these controls.

The filename `SECURITY.md` follows GitHub's recognized security-policy convention (GitHub, n.d.-a). Revisit this policy when the repository begins to publish maintained software, expands its activities, or changes reporting arrangements. Record revisions and approval dates. Do not represent an unimplemented control as operational.

This revision records the public release and observed configuration without retroactively certifying that pre-launch requirements were satisfied. No additional licence, external contribution agreement, security certification or payment arrangement is authorized merely by committing this revision.

## References (APA 7)

GitHub. (n.d.-a). *Adding a security policy to your repository*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy

GitHub. (n.d.-b). *Coordinated disclosure of security vulnerabilities*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/code-security/concepts/vulnerability-reporting-and-management/coordinated-disclosure

GitHub. (n.d.-c). *Configuring private vulnerability reporting for a repository*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository

GitHub. (n.d.-d). *Privately reporting a security vulnerability*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately

GitHub. (n.d.-e). *Removing sensitive data from a repository*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

GitHub. (n.d.-f). *Reporting abuse or spam*. GitHub Docs. Retrieved December 4, 2026, from https://docs.github.com/en/communities/maintaining-your-safety-on-github/reporting-abuse-or-spam

GitHub. (2026, April 27). *GitHub Terms of Service*. GitHub Docs. https://docs.github.com/en/site-policy/github-terms/github-terms-of-service


