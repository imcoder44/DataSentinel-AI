import pytest

from src.datasentinel.ingestion.log_reader import read_log_file

def test_read_valid_file():
    content = read_log_file("data/sample_logs/pipeline_failure.log")

    assert "Starting ETL pipeline" in content
    assert "customer_region" in content

def test_missing_log_file():
    with pytest.raises(FileNotFoundError):
        read_log_file("data/sample_logs/missing.log")

def test_empty_log_file(tmp_path):
    empty_file = tmp_path / "empty.log"
    empty_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        read_log_file(empty_file)