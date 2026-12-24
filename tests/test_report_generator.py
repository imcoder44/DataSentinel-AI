
import json

from src.datasentinel.models.incident import Incident
from src.datasentinel.services.report_generator import ReportGenerator


def test_generate_incident_report(tmp_path):

    incident = Incident(
        error_type="MissingColumnError",
        severity="HIGH",
        root_cause="The customer_region column is missing.",
        evidence=["Column 'customer_region' not found"],
        recommendations=["Verify the source dataset schema."],
        confidence=0.95
    )

    generator = ReportGenerator(output_dir=str(tmp_path))

    report_path = generator.generate_report(incident)

    assert report_path.exists()

    report = json.loads(
        report_path.read_text(encoding="utf-8")
    )

    assert "generated_at" in report
    assert report["incident"]["error_type"] == "MissingColumnError"
    assert report["incident"]["severity"] == "HIGH"
