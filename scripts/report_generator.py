import csv
import html
import json
import os
from datetime import datetime, timezone


def summarize(results):
    total = len(results)
    passed = sum(1 for r in results if r["status"] == "PASS")
    return {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "score_percent": round(100 * passed / total, 1) if total else 0,
    }


def write_reports(config, results, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    summary = summarize(results)
    generated = datetime.now(timezone.utc).isoformat()

    report = {
        "organization": config["organization"],
        "framework": config["framework"],
        "generated_at": generated,
        "summary": summary,
        "results": results,
    }
    with open(os.path.join(output_dir, "compliance_report.json"), "w") as f:
        json.dump(report, f, indent=2)

    with open(os.path.join(output_dir, "compliance_report.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["id", "name", "status", "evidence", "collected_at"])
        w.writeheader()
        w.writerows(results)

    rows = ""
    for r in results:
        color = "#2e7d32" if r["status"] == "PASS" else "#c62828"
        rows += (f"<tr><td>{html.escape(r['id'])}</td><td>{html.escape(r['name'])}</td>"
                 f"<td style='color:{color};font-weight:bold'>{r['status']}</td>"
                 f"<td>{html.escape(r['evidence'])}</td></tr>\n")
    page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Compliance Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #ccc;padding:8px;text-align:left}}th{{background:#eee}}</style></head>
<body>
<h1>{html.escape(config['organization'])} - Compliance Report</h1>
<p>Framework: {html.escape(config['framework'])} | Generated: {generated}</p>
<p><b>Score: {summary['score_percent']}%</b> ({summary['passed']}/{summary['total']} passed)</p>
<table><tr><th>ID</th><th>Check</th><th>Status</th><th>Evidence</th></tr>
{rows}</table></body></html>"""
    with open(os.path.join(output_dir, "compliance_report.html"), "w") as f:
        f.write(page)

    return summary
