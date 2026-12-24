# Guide developpeur

1. Creer une branche, ne jamais travailler directement sur main.
2. Installer le hook : `pip install pre-commit && pre-commit install`.
3. Pousser, puis ouvrir une pull request.
4. Job rouge : ouvrir le journal, corriger la cause, pousser de nouveau.

| Job | Signification | Action |
|---|---|---|
| lint | Erreur de style ou import inutile | Corriger le code |
| secrets | Secret detecte | Revoquer le secret, puis nettoyer |
| sast | Code dangereux | Exemple : requete parametree |
| sca / image | Bibliotheque vulnerable | Monter de version |
| iac | Mauvaise configuration | Corriger Dockerfile ou Terraform |

Faux positif : ajouter une exception datee dans `.trivyignore` via pull request.
Les commits sont signes avec une cle SSH.
