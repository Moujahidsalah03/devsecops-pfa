# PFA DevSecOps

Chaine CI/CD securisee pour une application Flask + PostgreSQL.
Schema : [docs/architecture.md](docs/architecture.md)

## Pipeline
| Etape | Outil | Bloque si |
|---|---|---|
| lint | Ruff | erreur |
| tests | pytest | echec ou couverture < 60 % |
| secrets | Gitleaks | secret detecte |
| sast | Semgrep | alerte ERROR |
| sca / image | Trivy | CVE haute ou critique corrigeable |
| iac | Hadolint, Checkov | non-conformite |
| staging-dast | Terraform, OWASP ZAP (scan actif) | alerte haute |
| production (simulee) | environnement GitHub | pas d'approbation |

Workflows annexes : `dashboard.yml` (Code scanning), `suivi.yml` (metriques, ticket en cas d'echec).

## Lancer en local (Docker requis)
    export DB_PASSWORD=$(openssl rand -hex 16)
    docker compose up --build      # http://localhost:8000

## Contribuer
`main` est protegee : branche, pull request, checks verts, commits signes.
Voir [docs/guide-developpeur.md](docs/guide-developpeur.md).

## Securite
Exceptions : [docs/exceptions-dast.md](docs/exceptions-dast.md). Triage : [docs/triage.md](docs/triage.md).
