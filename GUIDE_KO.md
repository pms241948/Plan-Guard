# Plan-Guard 사용 가이드

**Plan-Guard**의 설치, 실행 및 결과 확인 방법을 안내합니다.

---

## 1. 설치 (Installation)

### 방법 A: Python 패키지 (pip)
Python 3.8 이상이 필요합니다.

```bash
cd plan-guard
pip install .
```

### 방법 B: Docker 이미지
Docker가 설치되어 있어야 합니다.

```bash
cd plan-guard
docker build -t plan-guard .
```

---

## 2. 작업계획서 분석 (Execution)

### 입력 파일 준비
분석할 엑셀 파일(`plan.xlsx`)에 다음 컬럼들이 포함되어 있는지 확인하세요. (일부만 있어도 됩니다.)

- **Command**: 한 줄짜리 명령어 (예: `ls -la`)
- **ScriptContent**: 여러 줄로 된 쉘 스크립트
- **ConfigContent**: `docker-compose.yml`, `Makefile`, `.env` 등의 파일 내용 전체

### 실행 명령어

#### Python CLI 사용 시
```bash
# plan.xlsx를 분석하여 plan_checked.xlsx로 저장 (기본값)
plan-guard analyze plan.xlsx

# 출력 파일명을 지정하고 싶을 때
plan-guard analyze plan.xlsx --output my_report.xlsx
```

#### Docker 사용 시
현재 디렉토리를 컨테이너의 `/app` 경로에 마운트해야 합니다.

```bash
# Linux / Mac
docker run --rm -v $(pwd):/app plan-guard analyze /app/plan.xlsx

# Windows (PowerShell)
docker run --rm -v ${PWD}:/app plan-guard analyze /app/plan.xlsx
```

---

## 3. 서버 환경 수집 (선택 사항)

서버의 현재 상태(컨테이너, 포트 등)를 수집합니다.

1.  **수집 스크립트 실행**:
    ```bash
    chmod +x scripts/collect_env.sh
    ./scripts/collect_env.sh
    ```
    `env_output/` 폴더에 텍스트 파일들이 생성됩니다.

2.  **엑셀 변환**:
    ```bash
    python scripts/build_env_xlsx.py
    ```
    `env_output/env.xlsx` 파일이 생성됩니다.

---

## 4. 결과 확인

생성된 결과 엑셀 파일(`plan_checked.xlsx`)을 열어 다음 컬럼을 확인하세요.

- **RISK_LEVEL**:
    - `DANGER`: 고위험. 시스템 중단이나 삭제 명령이 포함됨.
    - `WARN`: 주의. 파일 변경, 설치, 설정 변경 등이 포함됨.
    - `SAFE`: 안전. 단순 조회 명령어.
- **TRIGGER_CMD**: 위험 등급을 유발한 구체적인 명령어 또는 패턴.
