
import json

from pydantic import ValidationError

from src.datasentinel.models.incident import Incident
from src.datasentinel.services.ollama_client import OllamaClient


class LLMAnalyzer:

    def __init__(self):
        self.client = OllamaClient()

    def analyze_logs(self, logs: str) -> Incident:
        system_prompt = """
        You are an expert Data Engineering Operations Engineer.

        Analyze the supplied pipeline logs and identify the failure.

        Return ONLY a valid JSON object with these fields:

        {
            "error_type": "string",
            "severity": "LOW | MEDIUM | HIGH | CRITICAL",
            "root_cause": "string",
            "evidence": ["string"],
            "recommendations": ["string"],
            "confidence": 0.0
        }

        Rules:
        1. Use only evidence available in the logs.
        2. Do not invent missing information.
        3. Severity must be one of the four allowed values.
        4. Confidence must be between 0.0 and 1.0.
        5. If the exact root cause is uncertain, clearly say so.
        6. Return JSON only. No Markdown or explanations.
        """

        prompt = f"""
        Analyze the following pipeline logs:

        {logs}
        """

        response = self.client.generate_response(
            f"{system_prompt}\n\n{prompt}"
        )

        try:
            incident_data = json.loads(response)
            return Incident.model_validate(incident_data)

        except (json.JSONDecodeError, ValidationError) as error:
            raise ValueError(
                f"AI returned an invalid incident response: {error}"
            ) from error
