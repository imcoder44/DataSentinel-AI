# DataSentinel AI — Autonomous Data Engineering Operations

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-2.14-E92063?logo=pydantic&logoColor=white)
![Ollama](https://img.shields.io/badge/LLM-Ollama-black?logo=ollama&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

[![GitHub Repository](https://img.shields.io/badge/GitHub-DataSentinel--AI-181717?logo=github)](https://github.com/imcoder44/DataSentinel-AI)

**An AI-powered tool for analyzing data pipeline failures, identifying root causes, and generating structured incident reports using locally deployed Large Language Models (LLMs).**

DataSentinel AI is a Python-based prototype designed to simplify data engineering troubleshooting. It reads pipeline logs, uses a locally hosted LLM through Ollama to analyze failures, validates the analysis using Pydantic, and generates structured JSON incident reports.

The project uses local AI inference to avoid depending on paid cloud-based LLM APIs.

## Key Features

- **Log Ingestion:** Reads and processes pipeline failure logs.
- **AI-Powered Analysis:** Uses Qwen 3.5 through Ollama to analyze errors.
- **Root Cause Analysis:** Identifies potential causes of pipeline failures based on log evidence.
- **Incident Classification:** Categorizes errors and assigns severity levels.
- **Structured Validation:** Uses Pydantic to validate AI-generated incident data.
- **Automated Reporting:** Generates timestamped JSON incident reports.
- **Application Logging:** Implements structured logging with rotating log files.
- **Configuration Management:** Centralizes application settings using environment variables.
- **CLI Interface:** Provides command-line access to the analysis workflow.

## Architecture



## Architecture

```mermaid
flowchart TD
    A["Pipeline Log File"] --> B["Log Reader"]
    B --> C["LLM Analyzer"]

    C --> D["Ollama Client"]
    D --> E["Qwen 3.5 4B"]
    E --> F["AI-Generated Analysis"]

    F --> G["JSON Parsing"]
    G --> H["Pydantic Validation"]
    H --> I["Validated Incident Model"]

    I --> J["Report Generator"]
    J --> K["JSON Incident Report"]

    L["Environment Configuration"] -.-> C
    L -.-> D
    L -.-> J

    M["Application Logging"] -.-> B
    M -.-> C
    M -.-> J
```


## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python 3.12 |
| AI / LLM | Ollama, Qwen 3.5 |
| Data Validation | Pydantic |
| HTTP Communication | Requests |
| Configuration | python-dotenv |
| CLI | argparse |
| Logging | Python Logging |
| Testing | pytest |
| Report Format | JSON |

## Project Structure

```text
DataSentinel-AI/
│
├── data/
│   └── sample_logs/
│       └── pipeline_failure.log
│
├── logs/
│
├── reports/
│
├── src/
│   └── datasentinel/
│       ├── ingestion/
│       │   └── log_reader.py
│       │
│       ├── analyzer/
│       │   ├── log_parser.py
│       │   └── llm_analyzer.py
│       │
│       ├── models/
│       │   └── incident.py
│       │
│       ├── services/
│       │   ├── ollama_client.py
│       │   ├── report_generator.py
│       │   └── logging_config.py
│       │
│       ├── config.py
│       └── main.py
│
├── tests/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### 1. Prerequisites

Install the following:

- Python 3.12
- Git
- Ollama

### 2. Clone the Repository

```bash
git clone https://github.com/imcoder44/DataSentinel-AI.git
cd DataSentinel-AI
```

### 3. Create a Virtual Environment

**Windows:**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using the example:

```powershell
Copy-Item .env.example .env
```

Default configuration:

```dotenv
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3.5:4b
OLLAMA_TIMEOUT=300

LOG_LEVEL=INFO
LOG_DIR=logs
REPORT_DIR=reports
```

### 6. Set Up Ollama

Download and install Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull qwen3.5:4b
```

Ensure Ollama is running before executing the application.

## Usage


## Application Demo

### Successful AI-powered incident analysis

![DataSentinel AI Execution](docs/images/datasentinel-execution.webp)

DataSentinel AI successfully analyzed a sample pipeline failure,
identified a schema mismatch, classified it as HIGH severity,
and generated a structured JSON incident report.


Analyze a pipeline log file:

```bash
python -m src.datasentinel.main analyze data/sample_logs/pipeline_failure.log
```

Display available CLI commands:

```bash
python -m src.datasentinel.main --help
```

Display application version:

```bash
python -m src.datasentinel.main --version
```

<!-- ## Sample Incident Report

DataSentinel AI generates structured JSON reports containing:

```json
{
  "error_type": "Schema Mismatch",
  "severity": "HIGH",
  "root_cause": "The pipeline expected a customer_region column that was missing from the incoming dataset.",
  "evidence": [
    "Missing column: customer_region",
    "Schema validation failed"
  ],
  "recommendations": [
    "Verify the upstream source schema.",
    "Check recent changes to the data ingestion process."
  ],
  "confidence": 0.95
}
``` -->


## Sample Incident Report

DataSentinel AI generates structured JSON incident reports
containing incident classification, severity, root cause,
supporting evidence, remediation recommendations, and
model-reported confidence.

**Example: Schema Mismatch — HIGH Severity**

- Missing column: `customer_region`
- Root cause: The pipeline attempted to access a column
  that does not exist in the source dataset.
- Recommendations: Validate source schema and update
  pipeline configuration.

View the complete [sample JSON incident report](docs/examples/sample_incident_report.json).


*Illustrative example of the report structure.*

Reports are saved in the `reports/` directory.

## Running Tests

Run the complete test suite:

```bash
python -m pytest -v
```

The current test suite covers configuration, log ingestion, incident validation, Ollama communication, AI analysis, and report generation.

## Current Development Status

Implemented:

- [x] Log ingestion
- [x] Local LLM integration using Ollama
- [x] AI-powered incident analysis
- [x] Incident severity classification
- [x] Pydantic-based validation
- [x] JSON incident report generation
- [x] Structured application logging
- [x] Environment-based configuration
- [x] Command-line interface
- [x] Initial automated test suite

Planned improvements:

- [ ] Support for additional log formats
- [ ] Advanced rule-based log parsing
- [ ] Historical incident tracking
- [ ] Integration with data pipeline monitoring platforms
- [ ] Automated alerting and notifications
- [ ] AI-assisted remediation workflows
- [ ] Data engineering platform integrations

## Project Goal

The long-term goal of DataSentinel AI is to evolve into an intelligent data engineering operations assistant capable of detecting, analyzing, and helping resolve data pipeline failures.

---

**Built with Python, Pydantic, Ollama, and local LLMs.**
