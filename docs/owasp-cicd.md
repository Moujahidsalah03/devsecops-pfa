# OWASP Top 10 CI/CD : controles et preuves

| Risque | Controle en place | Reste a faire |
|---|---|---|
| SEC-1 Controle des flux | PR obligatoire, checks, approbation de production | Revue par une 2e personne |
| SEC-2 Identites et acces | Jeton en lecture seule par defaut, CODEOWNERS | Revue periodique des acces |
| SEC-3 Chaine de dependances | SCA, Dependabot, versions figees | Depot de paquets prive |
| SEC-4 Pipeline empoisonne | main protegee, pas de pull_request_target | Proteger les branches de travail |
| SEC-5 Controles d'acces du pipeline | Droits par job, environnement production | Separation des roles |
| SEC-6 Gestion des identifiants | Gitleaks, GitHub Secrets, OIDC (Cosign), Vault (demo) | Rotation planifiee |
| SEC-7 Configuration systeme | Runners ephemeres heberges | Audit de l'organisation |
| SEC-8 Services tiers | Actions epinglees par SHA | Liste d'actions autorisees |
| SEC-9 Integrite des artefacts | Signature, verification, digest, Kyverno | Attestation de provenance SLSA |
| SEC-10 Journalisation et visibilite | Journaux Actions, metriques, Telegram, tickets | Conservation centralisee des journaux |
