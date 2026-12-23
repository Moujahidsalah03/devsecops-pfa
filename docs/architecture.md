# Architecture du pipeline

```mermaid
flowchart LR
  A[Commit] --> B[lint, tests, secrets, SAST, SCA, IaC]
  B --> C[Image : build, scan, SBOM, signature]
  C --> D[Staging Terraform]
  D --> E[DAST ZAP]
  E --> F{Quality gate}
  F -- OK --> G[Production simulee]
  F -- KO --> H[Blocage]
```
