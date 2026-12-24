# Triage et taux de faux positifs

Perimetre : alertes DAST de risque moyen (scans du 23/12/2026).

| Alerte | Decision |
|---|---|
| Absence of Anti-CSRF Tokens | Vraie alerte, corrigee |
| Anti-CSRF Tokens Check | Vraie alerte, corrigee |
| CSP : directive sans fallback | Vraie alerte, corrigee |
| HTTP Only Site | Risque accepte (preproduction locale) |
| Bypassing 403 | Faux positif |

Taux de faux positifs : 1 alerte sur 5, soit 20 %.
Les alertes de Code scanning n'ont pas encore ete triees et ne sont pas comptees.
