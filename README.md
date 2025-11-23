# Plan-Guard

**Plan-Guard** is a static analysis CLI tool designed to assess the risk level of Linux and Docker commands within an Excel work plan (`plan.xlsx`). It helps prevent accidental execution of dangerous operations by classifying commands as **SAFE**, **WARN**, or **DANGER**.

[한국어 설명 (Korean README)](README_KO.md) | [User Guide (English)](GUIDE.md) | [사용 가이드 (Korean)](GUIDE_KO.md)

## Features

- **Risk Analysis**: Classifies commands into `SAFE`, `WARN`, `DANGER`.
- **Multi-Target Analysis**: Scans `Command` (single line), `ScriptContent` (multi-line scripts), and `ConfigContent` (docker-compose.yml, Makefile, etc.).
- **Smart Detection**: Ignores comments, filenames, and non-command text using heuristics.
- **Offline Capable**: Deployable via `pip` or Docker in offline environments.
- **Environment Collection**: Scripts to collect server state (Phase 2).

## Installation

### Option 1: via pip (Local)
```bash
pip install .
```

### Option 2: via Docker (Container)
```bash
docker build -t plan-guard .
```

## Usage

### Analyze Work Plan
Prepare your `plan.xlsx` with columns: `Command`, `ScriptContent`, or `ConfigContent`.

**Using CLI:**
```bash
plan-guard analyze plan.xlsx
```
Output will be saved to `plan_checked.xlsx`.

**Using Docker:**
```bash
docker run --rm -v $(pwd):/app plan-guard analyze /app/plan.xlsx
```

## Risk Levels

| Level | Description | Examples |
| :--- | :--- | :--- |
| **DANGER** | Critical operations | `rm -rf`, `systemctl stop`, `reboot` |
| **WARN** | Modifications/Installs | `cp`, `mv`, `chmod`, `docker-compose` |
| **SAFE** | Read-only operations | `ls`, `cat`, `ps`, `grep` |

## License
MIT License
