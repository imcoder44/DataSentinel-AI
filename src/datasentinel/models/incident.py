from enum import Enum

from pydantic import BaseModel, ConfigDict, Field

class SeverityLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class Incident(BaseModel):
    model_config = ConfigDict(extra="forbid")

    error_type: str = Field(
        min_length = 3,
        max_length = 100 
    )

    severity: SeverityLevel

    root_cause: str = Field(min_length =  10)

    evidence: list[str] = Field(min_length = 1)

    recommendations: list[str] = Field(min_length = 1)

    confidence: float = Field(ge = 0.0, le = 1.0)
