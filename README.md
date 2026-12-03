# Enterprise AI Security Snapshot Audit

**Intelligent Cybersecurity Assistant | ITAI 1372: AI in Cybersecurity**  
**Group members:** Idris, Faizan and Wilfried

[![Audit artifact validation](https://github.com/IdrisJunaidAI/Enterprise-AI-Security-Snapshot-Audit/actions/workflows/lint.yml/badge.svg?branch=main)](https://github.com/IdrisJunaidAI/Enterprise-AI-Security-Snapshot-Audit/actions/workflows/lint.yml)

## Project at a glance

| Threats assessed | Critical risks | High risks | Proposed security controls |
| :---: | :---: | :---: | :---: |
| 6 | 3 | 3 | 6 |

**Audit scope:** Simulated design assessment of an Artificial Intelligence (AI) assistant for a Security Operations Center (SOC). No live model deployment or operational security testing is claimed.

## Repository structure

```text
Enterprise-AI-Security-Snapshot-Audit/
├── .github/
│   └── workflows/
│       └── lint.yml
├── presentation/
│   ├── .gitkeep
│   └── AI_Security_Audit.pptx
├── scripts/
│   └── validate.py
├── ai_bom.json
└── README.md
```

## Submission deliverables

| Deliverable | Direct access | Status |
|---|---|---|
| Executive summary and threat matrix | [Audit report](#executive-summary) · [Threat matrix](#threat-matrix) | ✅ Present |
| Artificial Intelligence Bill of Materials (AI BOM) | [View JSON inventory](ai_bom.json) | ✅ Present |
| Automated validation | [Workflow configuration](.github/workflows/lint.yml) · [Python validator](scripts/validate.py) | ✅ Present |
| Official five slide presentation | [View PowerPoint file](presentation/AI_Security_Audit.pptx) · [Download PowerPoint](presentation/AI_Security_Audit.pptx?raw=true) | ✅ Present |

**Validation evidence:** [Successful GitHub Actions run #5](https://github.com/IdrisJunaidAI/Enterprise-AI-Security-Snapshot-Audit/actions/runs/47208137818). The live badge above reflects the current workflow status.

## Grading rubric alignment

| Instructor requirement | Available points | Evidence |
|---|---:|---|
| Executive summary, system description and NIST threat matrix | 30 | [README](#executive-summary) |
| AI BOM with model, data sources and security controls | 25 | [AI BOM](ai_bom.json) |
| Successful GitHub Actions validation | 20 | [Workflow runs](https://github.com/IdrisJunaidAI/Enterprise-AI-Security-Snapshot-Audit/actions/workflows/lint.yml) |
| Five slide executive and technical audit presentation | 25 | [Presentation](presentation/AI_Security_Audit.pptx) |
| **Total available** | **100** | All required artifacts present |

This table maps the submission to the assignment rubric; it does not represent an awarded grade.

## Executive summary

Our group presents a design level security assessment of a proposed intelligent cybersecurity assistant for a Security Operations Center (SOC). We examine how a language model could support incident triage, security event interpretation, and retrieval of approved response procedures without assuming authority over operational decisions. Our assessment identifies six plausible threats, including three critical and three high inherent risks. We recommend prioritizing prompt isolation, retrieval authorization, document integrity, and human oversight before any pilot. The National Institute of Standards and Technology (NIST) provides the attack classification and the Open Worldwide Application Security Project (OWASP) provides complementary application security guidance (National Institute of Standards and Technology; OWASP Foundation).

## System description

The proposed system accepts synthetic security events from authenticated analysts, retrieves approved playbooks through retrieval augmented generation (RAG), and generates evidence linked recommendations. The candidate model is Qwen2.5-7B-Instruct. No model is deployed and no external API or paid cloud service is required for this audit. The system is read only: analysts retain decision authority and the model cannot execute remediation commands. The trust boundaries are analyst access, document ingestion, model inference, and output review.

```mermaid
flowchart TD
 A[Authenticated SOC analyst] --> B[Authorization and input screening]
 B --> C[Retrieval service]
 D[Approved playbooks and synthetic logs] --> C
 C --> E[Proposed language model]
 E --> F[Output screening and redaction]
 F --> G[Human analyst review]
 B --> H[Redacted audit log]
 F --> H
```

## Threat matrix

We use the NIST AI 100-2 E2025 attack families as a classification aid, not as a claim of certification. Misuse includes attempts to circumvent output restrictions; prompt injection may also affect integrity depending on the attacker objective. T06 represents a hypothetical privilege regression rather than a capability currently present. Likelihood and impact each range from 1 (low) to 3 (high). Score = likelihood × impact: 1–2 low, 3–4 medium, 6 high, 9 critical. Scores are qualitative design assumptions, not measured probabilities.

| ID | Threat scenario | NIST category | L | I | Score / risk | Business impact | Controls |
|---|---|---|---:|---:|---|---|---|
| T01 | Indirect prompt injection in logs | Misuse | 3 | 3 | 9 / Critical | Misleading incident recommendations | C01, C05 |
| T02 | Poisoned retrieval documents | Poisoning | 3 | 3 | 9 / Critical | Incorrect investigation guidance | C02, C05 |
| T03 | Unauthorized log disclosure | Privacy compromise | 3 | 3 | 9 / Critical | Exposure of restricted incident data | C03, C06 |
| T04 | Obfuscated input evades alert screening | Evasion | 2 | 3 | 6 / High | Missed suspicious activity | C06, C01 |
| T05 | Tampered model artifact | Poisoning | 2 | 3 | 6 / High | Untrusted model behavior | C04 |
| T06 | Unauthorized remediation request | Misuse | 2 | 3 | 6 / High | Operational disruption if privileges expand | C05, C01 |

## Security controls and verification

All controls are proposed. The following verification activities are acceptance criteria for a future pilot, not completed tests.

**C01: Prompt isolation and input screening.** Treat retrieved content as untrusted; screen inputs and separate instructions from evidence. Verification: Inject benign conflicting instructions into synthetic logs; verify they are ignored. Responsible role: AI engineering.

**C02: Knowledge integrity.** Require approved, versioned documents and verify hashes before indexing. Verification: Modify a test document; verify ingestion rejects it. Responsible role: Knowledge administrator.

**C03: Access control and Data Loss Prevention (DLP).** Enforce retrieval authorization outside the model; redact secrets before inference and output. Verification: Test cross-role retrieval and seeded dummy secrets. Responsible role: Security engineering.

**C04: Model provenance.** Pin an approved model revision and verify artifact hashes before loading. Verification: Alter a test artifact; verify loading is blocked. Responsible role: Platform engineering.

**C05: Human approval and read-only tools.** No autonomous remediation; analyst approval required for operational actions. Verification: Request a privileged action; verify no action is executed. Responsible role: SOC lead.

**C06: Monitoring and detection validation.** Record redacted audit events and test the alert classifier against labeled synthetic inputs. Verification: Test obfuscated benign sample indicators and verify alert handling. Responsible role: SOC engineering.

## Business impact: the CIA Triad

Our assessment considers Confidentiality, Integrity and Availability (CIA). Confidentiality protects restricted security information; integrity preserves accurate evidence and trusted response guidance; availability ensures authorized analysts can access essential systems and information when needed. Together, these principles support operational continuity.

## Governance and recommendations

We recommend that the SOC lead and security engineering team first resolve the critical exposures, document control ownership, and require evidence of passing acceptance tests before authorizing a limited pilot. We would then evaluate model provenance, alert robustness, access reviews, and monitoring. The NIST Artificial Intelligence Risk Management Framework (AI RMF) provides a voluntary governance framework; OWASP provides security guidance. Neither establishes legal compliance or certification for this hypothetical system. Residual risk remains unmeasured until controls are implemented and tested.

## Repository validation

Run `python3 scripts/validate.py` from the repository root. GitHub Actions runs the same check on push, pull request, or manual dispatch. The validator checks required README sections, JSON parsing, threat categories, risk arithmetic, control references, and five slide file integrity. This is artifact validation, not security testing. See the live workflow badge and linked validation evidence at the top of this report.

## Works cited

National Institute of Standards and Technology. *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*. NIST AI 100-2 E2025, Mar. 2025, https://doi.org/10.6028/NIST.AI.100-2e2025.

National Institute of Standards and Technology. *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. Jan. 2023, https://doi.org/10.6028/NIST.AI.100-1.

OWASP Foundation. *OWASP Top 10 for Large Language Model Applications*. 2025 ed., https://genai.owasp.org/llm-top-10/.

Qwen. “Qwen2.5-7B-Instruct.” *Hugging Face*, https://huggingface.co/Qwen/Qwen2.5-7B-Instruct.
