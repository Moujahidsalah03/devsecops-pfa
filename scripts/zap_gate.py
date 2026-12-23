import json
import sys

report = json.load(open(sys.argv[1]))
high = [a["alert"] for s in report.get("site", []) for a in s["alerts"] if a["riskcode"] == "3"]
print("Alertes DAST à risque élevé :", high or "aucune")
sys.exit(1 if high else 0)
