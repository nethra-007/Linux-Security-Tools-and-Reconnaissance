"""Write JSON and HTML reports from ReconLab results."""
import html
import json
from pathlib import Path
from datetime import datetime, timezone

def write_report(title, data, output_dir="reports"):
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "project": "ReconLab",
        "title": title,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "results": data,
    }
    json_path = out / "latest.json"
    html_path = out / "latest.html"
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    pretty = html.escape(json.dumps(payload, indent=2))
    html_path.write_text(
        "<!doctype html><html><head><meta charset='utf-8'><title>ReconLab Report</title>"
        "<style>body{font:16px system-ui;max-width:1000px;margin:40px auto;padding:0 20px}"
        "pre{background:#f3f4f6;padding:20px;overflow:auto;border-radius:8px}</style>"
        "</head><body><h1>ReconLab Security Assessment</h1>"
        "<p>Training report. Validate findings before drawing conclusions.</p>"
        f"<pre>{pretty}</pre></body></html>",
        encoding="utf-8",
    )
    return str(json_path), str(html_path)
