<div align="center">

# 🦆 DuckLake: Medallion Lakehouse Ingestion & Transformation Engine

**Production-grade, modular Lakehouse pipeline implementing Medallion Architecture (Bronze ➔ Silver) powered by DuckDB, Parquet, and Python.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![DuckDB](https://img.shields.io/badge/DuckDB-In--Process%20OLAP-FFF000?style=for-the-badge&logo=duckdb&logoColor=black)](https://duckdb.org)
[![Parquet](https://img.shields.io/badge/Storage-Apache%20Parquet-blue?style=for-the-badge&logo=apache&logoColor=white)](https://parquet.apache.org)
[![Architecture](https://img.shields.io/badge/Pattern-Medallion%20Lakehouse-success?style=for-the-badge)](https://www.databricks.com/glossary/medallion-architecture)

</div>

---

## 📌 Overview

**DuckLake** is a high-performance, lightweight Lakehouse processing engine designed for reproducible data ingestion and analytical transformations. Built with clean software design patterns (Factory, Template Method), it extracts data from external REST APIs, persists raw immutable snapshots in the **Bronze layer**, and executes vectorized columnar transformations using **DuckDB** to produce sanitized, strongly-typed **Silver layer** Parquet datasets.

---

## 🏗️ Architecture & Medallion Flow

```mermaid
flowchart LR
    subgraph Ingestion ["1. Extraction Layer"]
        API["External REST APIs"] --> Factory["Extractor Factory"]
        Factory --> BaseExt["API Extractor"]
    end

    subgraph Bronze ["2. Bronze Layer (Raw)"]
        BaseExt --> |Append-Only Parquet| RawData["Bronze Parquet Store<br/><code>Data/bronze/</code>"]
    end

    subgraph Silver ["3. Silver Layer (Sanitized)"]
        RawData --> Duck["DuckDB Engine<br/>Vectorized SQL Transformation"]
        Duck --> |Validated & Cast| CleanData["Silver Parquet Store<br/><code>Data/silver/</code>"]
    end

    subgraph State ["4. Pipeline Metadata"]
        CleanData --> St["State Tracker<br/><code>state.json</code>"]
        CleanData --> Log["Structured Logger<br/><code>logs/pipeline.log</code>"]
    end
```

---

## ⚡ Key Highlights & Engineering Features

- 🏛️ **Medallion Data Architecture:** Clear boundary separation between raw immutable ingests (Bronze) and cleaned analytical views (Silver).
- 🦆 **Vectorized In-Process SQL:** Leverages DuckDB for high-speed, zero-copy transformations on Apache Parquet files without heavy distributed cluster overhead.
- 🏭 **Extensible Extractor Factory:** Dynamic extractor initialization allowing seamless addition of new data sources (APIs, databases, webhooks).
- 🔄 **Incremental State Management:** Tracks pipeline execution runs and watermarks in `state/state.json` to prevent duplicated ingestion.
- 📝 **Structured Enterprise Logging:** Comprehensive contextual logging across all lifecycle stages with error stack trace capture.

---

## 📁 Repository Structure

```text
ducklake_project/
├── Data/
│   ├── bronze/                   # Raw immutable Parquet extracts
│   └── silver/                   # Cleaned, validated, strongly-typed Parquet
├── logs/                         # Pipeline execution logs
├── state/                        # Ingestion watermarks and state tracking
├── src/
│   ├── config/                   # Path constants and environment settings
│   ├── core/                     # Abstract pipeline base classes (Template Method)
│   ├── ingestion/                # Extractor interfaces & factory implementations
│   ├── pipelines/                # Concrete domain pipelines (e.g., ProductPipeline)
│   ├── transformation/           # DuckDB SQL transformations (Bronze -> Silver)
│   └── utils/                    # Shared enterprise utilities (logging, helpers)
├── main.py                       # Application entry point
└── requirements.txt              # Production dependency specifications
```

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.10+
- Virtual environment tool (`venv` or `conda`)

### 2. Installation
```bash
# Clone the repository
git clone https://github.com/2r41r43r34g1rvcqdsad/ducklake_project.git
cd ducklake_project

# Create and activate virtual environment
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Running the Pipeline
```bash
python main.py
```

The pipeline will:
1. Extract data via the configured extractor factory.
2. Persist the raw timestamped payload to `Data/bronze/`.
3. Execute DuckDB vectorized transformations and save output to `Data/silver/`.
4. Update execution watermarks in `state/state.json`.

---

## 👤 Author

**Kapil Kumar Mishra**
- **Role:** Data & AI Engineer
- **LinkedIn:** [Kapil Kumar Mishra](https://www.linkedin.com/in/kapil-kumar-mishra-490b981b4)
- **GitHub:** [@2r41r43r34g1rvcqdsad](https://github.com/2r41r43r34g1rvcqdsad)
- **Email:** mishrakap9685@gmail.com