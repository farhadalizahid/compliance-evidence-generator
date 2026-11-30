import os

from audit_logger import log_event
from evidence_collector import BASE_DIR, collect_all, load_config
from report_generator import write_reports


class ComplianceWorkflow:
    def __init__(self):
        self.output_dir = os.path.join(BASE_DIR, "output")
        self.config = None
        self.results = []
        self.summary = {}

    def load_configuration(self):
        self.config = load_config()
        log_event("config_loaded", "INFO", "Configuration loaded")

    def collect_evidence(self):
        self.results = collect_all(self.config)
        log_event("evidence_collected", "INFO", f"{len(self.results)} checks run")

    def generate_reports(self):
        self.summary = write_reports(self.config, self.results, self.output_dir)
        log_event("reports_generated", "INFO", f"Saved in {self.output_dir}")

    def display_summary(self):
        s = self.summary
        print("\n===== COMPLIANCE SUMMARY =====")
        print(f"Organization : {self.config['organization']}")
        print(f"Framework    : {self.config['framework']}")
        print(f"Passed       : {s['passed']}/{s['total']} ({s['score_percent']}%)")
        for r in self.results:
            print(f"  [{r['status']}] {r['id']} - {r['name']}")
        print(f"Reports in   : {self.output_dir}")

    def run_full_compliance_cycle(self):
        log_event("workflow_start", "INFO", "Full compliance cycle started")
        self.load_configuration()
        self.collect_evidence()
        self.generate_reports()
        self.display_summary()
        log_event("workflow_complete", "INFO", f"Score {self.summary['score_percent']}%")


if __name__ == "__main__":
    ComplianceWorkflow().run_full_compliance_cycle()
