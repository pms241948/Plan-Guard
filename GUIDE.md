# Plan-Guard User Guide

This guide explains how to install, run, and interpret results with **Plan-Guard**.

---

## 1. Installation

### Method A: Python Package (pip)
Requires Python 3.8+.

```bash
cd plan-guard
pip install .
```

### Method B: Docker Image
Requires Docker.

```bash
cd plan-guard
docker build -t plan-guard .
```

---

## 2. Analyzing Work Plans

### Input File Preparation
Prepare an Excel file (e.g., `plan.xlsx`) with the following columns:

- **Command**: Single line commands (e.g., `ls -la`).
- **ScriptContent**: Multi-line shell scripts.
- **ConfigContent**: Content of configuration files like `docker-compose.yml`, `Makefile`, `.env`.

### Execution

#### Using Python CLI
```bash
# Analyze plan.xlsx and save to plan_checked.xlsx (default)
plan-guard analyze plan.xlsx

# Specify output filename
plan-guard analyze plan.xlsx --output my_report.xlsx
```

#### Using Docker
Mount the current directory to `/app` in the container.

```bash
# Linux / Mac
docker run --rm -v $(pwd):/app plan-guard analyze /app/plan.xlsx

# Windows (PowerShell)
docker run --rm -v ${PWD}:/app plan-guard analyze /app/plan.xlsx
```

---

## 3. Server Environment Collection (Optional)

Collect server state for future analysis.

1.  **Run Collection Script**:
    ```bash
    chmod +x scripts/collect_env.sh
    ./scripts/collect_env.sh
    ```
    Creates text files in `env_output/`.

2.  **Convert to Excel**:
    ```bash
    python scripts/build_env_xlsx.py
    ```
    Creates `env_output/env.xlsx`.

---

## 4. Interpreting Results

Open the output Excel file (`plan_checked.xlsx`) and check these columns:

- **RISK_LEVEL**:
    - `DANGER`: High risk. Requires careful review.
    - `WARN`: Moderate risk. Changes system state.
    - `SAFE`: Low risk. Read-only.
- **TRIGGER_CMD**: The specific command or pattern that triggered the risk level.
