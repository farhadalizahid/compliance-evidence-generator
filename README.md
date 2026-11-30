# Compliance Evidence Generator

A Python tool that audits a Linux system against a configurable security baseline and generates audit-ready evidence reports in JSON, CSV, and HTML.

Built as part of the Al Nafi AIOps program (Lab 37: Government Enterprise Pack Compliance Evidence Generator).

## Features
- Config-driven checks defined in YAML, so you can add checks without changing code
- Four check types: `file_exists`, `file_permission`, `file_contains`, `command`
- Evidence for every result (actual file mode, pattern found, command output)
- Append-only JSON audit log of every action in the run
- Reports in JSON, CSV, and HTML with a compliance score

## Project Structure
```
compliance-lab/
├── config/
│   └── compliance_config.yaml   # checks and settings
├── scripts/
│   ├── audit_logger.py          # writes audit events to logs/
│   ├── evidence_collector.py    # runs the checks, collects evidence
│   ├── report_generator.py      # builds JSON / CSV / HTML reports
│   ├── compliance_workflow.py   # runs the full compliance cycle
│   └── generate_sample.sh       # one-command demo
├── logs/                        # audit.log (generated)
├── output/                      # reports (generated)
└── templates/
```

## Requirements
- Python 3
- PyYAML: `sudo apt install -y python3-yaml` (or `pip3 install pyyaml`)

## Usage
```bash
git clone https://github.com/farhadalizahid/compliance-evidence-generator.git
cd compliance-evidence-generator
chmod +x scripts/generate_sample.sh
./scripts/generate_sample.sh
```
Or run the workflow directly:
```bash
python3 scripts/compliance_workflow.py
```

## Example Check
```yaml
checks:
  - id: AC-03
    name: SSH root login disabled
    type: file_contains
    file: /etc/ssh/sshd_config
    pattern: '^\s*PermitRootLogin\s+no'
```

## Output
| File | Purpose |
|---|---|
| `output/compliance_report.json` | Full machine-readable report |
| `output/compliance_report.csv` | Spreadsheet-friendly results |
| `output/compliance_report.html` | Human-readable report with score |
| `logs/audit.log` | Timeline of every action (JSON lines) |

## Screenshots
_Add screenshots of the terminal summary and the HTML report here._

## What I Learned
- Writing compliance-as-code with YAML-driven checks
- Producing audit evidence and tamper-evident logs
- Generating multi-format reports with Python

## Author
Farhad Ali Zahid, [LinkedIn](https://www.linkedin.com/in/farhad-ali-zahid-99a846446)
