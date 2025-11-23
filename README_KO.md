# Plan-Guard

**Plan-Guard**는 엑셀 작업계획서(`plan.xlsx`)에 포함된 Linux 및 Docker 명령어의 위험도를 정적으로 분석하는 CLI 도구입니다. 명령어의 위험도를 **SAFE**, **WARN**, **DANGER**로 분류하여 위험한 작업의 실수로 인한 사고를 예방합니다.

[English README](README.md) | [User Guide (English)](GUIDE.md) | [사용 가이드 (Korean)](GUIDE_KO.md)

## 주요 기능

- **위험도 분석**: 명령어를 `SAFE`, `WARN`, `DANGER` 등급으로 분류합니다.
- **다양한 분석 대상**: `Command` (단일 명령어), `ScriptContent` (스크립트), `ConfigContent` (docker-compose.yml, Makefile 등 설정 파일) 컬럼을 모두 분석합니다.
- **스마트 탐지**: 주석, 파일명, 일반 텍스트는 분석에서 제외합니다.
- **오프라인 지원**: `pip` 설치 또는 Docker 이미지를 통해 오프라인 환경에서도 실행 가능합니다.
- **서버 환경 수집**: 서버 상태를 수집하는 스크립트를 제공합니다 (Phase 2).

## 설치 방법

### 방법 1: pip 설치 (로컬)
```bash
pip install .
```

### 방법 2: Docker 빌드 (컨테이너)
```bash
docker build -t plan-guard .
```

## 사용 방법

### 작업계획서 분석
`plan.xlsx` 파일에 `Command`, `ScriptContent`, `ConfigContent` 컬럼을 작성한 후 실행합니다.

**CLI 실행:**
```bash
plan-guard analyze plan.xlsx
```
결과는 `plan_checked.xlsx`로 저장됩니다.

**Docker 실행:**
```bash
docker run --rm -v $(pwd):/app plan-guard analyze /app/plan.xlsx
```

## 위험도 등급

| 등급 | 설명 | 예시 |
| :--- | :--- | :--- |
| **DANGER** | 치명적인 시스템 변경 | `rm -rf`, `systemctl stop`, `reboot` |
| **WARN** | 파일 변경 및 설치 | `cp`, `mv`, `chmod`, `docker-compose` |
| **SAFE** | 단순 조회 | `ls`, `cat`, `ps`, `grep` |

## 라이선스
MIT License
