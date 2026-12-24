
import argparse
import logging
import sys
from pathlib import Path

from src.datasentinel.analyzer.llm_analyzer import LLMAnalyzer
from src.datasentinel.ingestion.log_reader import read_log_file
from src.datasentinel.services.report_generator import ReportGenerator
from src.datasentinel.services.logging_config import setup_logging


logger = setup_logging()


def analyze_log_file(file_path: str) -> Path:

    logger.info("Starting DataSentinel AI analysis")
    logger.info("Input file: %s", file_path)

    print("\nDataSentinel AI - Log Analysis")
    print("=" * 40)

    print("\n[1/3] Reading log file...")

    logs = read_log_file(file_path)

    logger.info("Log file successfully read")

    print("[2/3] Analyzing logs with Qwen...")

    logger.info("Starting Qwen-based incident analysis")

    analyzer = LLMAnalyzer()

    incident = analyzer.analyze_logs(logs)

    logger.info(
        "Incident detected | Type: %s | Severity: %s",
        incident.error_type,
        incident.severity.value
    )

    print("\nIncident detected:")
    print(f"Error type : {incident.error_type}")
    print(f"Severity   : {incident.severity.value}")
    print(f"Root cause : {incident.root_cause}")

    print("\n[3/3] Generating incident report...")

    logger.info("Generating incident report")

    generator = ReportGenerator()

    report_path = generator.generate_report(incident)

    logger.info(
        "Incident report saved: %s",
        report_path
    )

    print(f"\nReport saved: {report_path.resolve()}")

    logger.info("Analysis completed successfully")

    return report_path


def create_parser() -> argparse.ArgumentParser:

    parser = argparse.ArgumentParser(
        prog="datasentinel",
        description="AI-powered Data Engineering Incident Analyzer"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="DataSentinel AI 0.1.0"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyze a pipeline log file"
    )

    analyze_parser.add_argument(
        "file",
        type=Path,
        help="Path to the pipeline log file"
    )

    return parser


def main():

    parser = create_parser()
    args = parser.parse_args()

    if args.command == "analyze":

        try:

            analyze_log_file(str(args.file))

        except (FileNotFoundError, ValueError, OSError, RuntimeError) as error:

            logger.exception("Analysis failed")

            print(
                f"\nError: {error}",
                file=sys.stderr
            )

            sys.exit(1)


if __name__ == "__main__":
    main()
