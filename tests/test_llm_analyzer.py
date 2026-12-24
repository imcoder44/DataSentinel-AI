
from src.datasentinel.analyzer.llm_analyzer import LLMAnalyzer
from src.datasentinel.ingestion.log_reader import read_log_file


def test_analyze_pipeline_failure():

    logs = read_log_file(
        "data/sample_logs/pipeline_failure.log"
    )

    analyzer = LLMAnalyzer()

    incident = analyzer.analyze_logs(logs)

    print("\nAI INCIDENT ANALYSIS")
    print(incident.model_dump_json(indent=4))

    assert incident.error_type
    assert incident.severity in ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
    assert incident.root_cause
    assert len(incident.evidence) > 0
    assert len(incident.recommendations) > 0
    assert 0.0 <= incident.confidence <= 1.0
