
import json
from datetime import datetime, timezone
from pathlib import Path

from src.datasentinel.config import get_settings
from src.datasentinel.models.incident import Incident


class ReportGenerator:

    def __init__(self, output_dir: str | None = None):

        settings = get_settings()

        self.output_dir = Path(
            output_dir or settings.report_dir
        )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def generate_report(self, incident: Incident) -> Path:

        generated_at = datetime.now(timezone.utc)

        report = {
            "generated_at": generated_at.isoformat(),
            "incident": incident.model_dump(mode="json")
        }

        filename = (
            "incident_report_"
            f"{generated_at.strftime('%Y%m%d_%H%M%S_%f')}.json"
        )

        report_path = self.output_dir / filename

        report_path.write_text(
            json.dumps(report, indent=4),
            encoding="utf-8"
        )

        return report_path
