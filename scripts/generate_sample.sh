#!/bin/bash
BASE="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$BASE/logs" "$BASE/output" "$BASE/templates"

echo "Generating sample audit events..."
python3 "$BASE/scripts/audit_logger.py"

echo "Running compliance workflow..."
python3 "$BASE/scripts/compliance_workflow.py"

echo "Output files:"
ls -l "$BASE/output"
