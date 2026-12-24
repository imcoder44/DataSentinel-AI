
import pytest
from pydantic import ValidationError

from src.datasentinel.models.incident import Incident


def test_valid_incident():
    incident = Incident(
        error_type="MissingColumnError",
        severity="HIGH",
        root_cause="The customer_region column is missing.",
        evidence=["ERROR Column 'customer_region' not found"],
        recommendations=["Check the source schema."],
        confidence=0.95,
    )

    assert incident.severity == "HIGH"
    assert incident.confidence == 0.95


def test_invalid_severity():
    with pytest.raises(ValidationError):
        Incident(
            error_type="MissingColumnError",
            severity="URGENT",
            root_cause="The customer_region column is missing.",
            evidence=["Column not found"],
            recommendations=["Check the schema."],
            confidence=0.95,
        )


def test_invalid_confidence():
    with pytest.raises(ValidationError):
        Incident(
            error_type="MissingColumnError",
            severity="HIGH",
            root_cause="The customer_region column is missing.",
            evidence=["Column not found"],
            recommendations=["Check the schema."],
            confidence=1.5,
        )
