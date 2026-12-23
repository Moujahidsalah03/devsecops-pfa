# PFA DevSecOps

## Lancer en local (Docker requis)
    export DB_PASSWORD=$(openssl rand -hex 16)
    docker compose up --build      # http://localhost:8000

## Tests
    pip install -r requirements-dev.txt && pytest -v

## Lancer le pipeline
1. Créer un dépôt GitHub vide, puis :
       git init -b main && git add . && git commit -m "version initiale"
       git remote add origin https://github.com/VOTRE_LOGIN/devsecops-pfa.git
       git push -u origin main
2. Onglet Actions : suivre l'exécution et corriger les jobs en échec.
3. Settings > Environments > production : ajouter "Required reviewers".
4. Settings > Branches : protéger main (PR, revue, checks obligatoires).

## Démonstration
    bash demo/vulnerable.sh && git push -u origin demo/vulnerable
Le pipeline doit échouer (SAST et SCA). Noter le résultat réel, capturer l'écran,
puis revenir sur main (`git switch main`) pour la version corrigée.

## Guide développeur
Installer `pre-commit` puis `pre-commit install`. Un job rouge = lire l'alerte, corriger,
ou demander une exception (identifiant, justification, approbateur, expiration ≤ 30 jours).

## Limites
Production simulée ; DAST passif (baseline) ; pas encore de DefectDojo, Vault ni Kubernetes.
