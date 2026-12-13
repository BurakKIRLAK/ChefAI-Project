# Project Export — MLOps_Project

**Root:** `/home/eray/Masaüstü/MLOps_Project`

**Files:** 67

---

## Contents

- `.dockerignore`
- `.env.example`
- `.exportignore`
- `.github/workflows/.gitkeep`
- `.github/workflows/ci.yml`
- `.gitignore`
- `.pre-commit-config.yaml`
- `AGENTS.md`
- `docker/.gitkeep`
- `docker/docker-compose.yml`
- `docker/Dockerfile`
- `docs/PIPELINE.md`
- `LICENSE`
- `Makefile`
- `monitoring/.gitkeep`
- `monitoring/prometheus.yml`
- `pyproject.toml`
- `README.md`
- `scripts/best_acc.py`
- `scripts/check_packages.py`
- `scripts/save_model_meta.py`
- `src/__init__.py`
- `src/api/.gitkeep`
- `src/api/__init__.py`
- `src/api/allergens.py`
- `src/api/main.py`
- `src/api/service.py`
- `src/data/01_download.py`
- `src/data/02_filter_broken.py`
- `src/data/03_deduplicate.py`
- `src/data/04_trim.py`
- `src/data/06_split.py`
- `src/data/07_renumber.py`
- `src/data/10_status.py`
- `src/data/11_manage.py`
- `src/data/__init__.py`
- `src/models/.gitkeep`
- `src/models/20_train.py`
- `src/models/21_evaluate.py`
- `src/models/22_explain.py`
- `src/models/23_tune.py`
- `src/models/__init__.py`
- `src/models/config.py`
- `src/models/dataset.py`
- `src/models/engine.py`
- `src/models/model.py`
- `src/models/trainer.py`
- `src/utils.py`
- `tests/.gitkeep`
- `tests/__init__.py`
- `tests/test_api.py`
- `tests/test_models.py`
- `tests/test_smoke.py`
- `tests/test_split.py`
- `docs/30_Foods_List.pdf` (159.5 KB, content omitted)
- `docs/MLOps From Code to Production.pdf` (5.1 MB, content omitted)
- `docs/MLOps_and_AI_Systems_Project_Pipeline.pdf` (200.5 KB, content omitted)
- `Makefile.bak` (2.5 KB, content omitted)
- `poetry.lock` (869.1 KB, content omitted)
- `src/data/__pycache__/02_filter_broken.cpython-312.pyc` (8.2 KB, content omitted)
- `src/data/__pycache__/03_deduplicate.cpython-312.pyc` (3.8 KB, content omitted)
- `src/data/__pycache__/04_trim.cpython-312.pyc` (3.6 KB, content omitted)
- `src/data/__pycache__/06_split.cpython-312.pyc` (4.0 KB, content omitted)
- `src/data/__pycache__/07_renumber.cpython-312.pyc` (5.8 KB, content omitted)
- `src/data/__pycache__/10_status.cpython-312.pyc` (7.5 KB, content omitted)
- `src/data/__pycache__/__init__.cpython-312.pyc` (156.0 B, content omitted)
- `src/models/__pycache__/__init__.cpython-312.pyc` (158.0 B, content omitted)
- `src/models/__pycache__/config.cpython-312.pyc` (3.9 KB, content omitted)
- `src/models/__pycache__/dataset.cpython-312.pyc` (5.7 KB, content omitted)
- `src/models/__pycache__/engine.cpython-312.pyc` (11.0 KB, content omitted)
- `src/models/__pycache__/model.cpython-312.pyc` (6.9 KB, content omitted)
- `src/models/__pycache__/trainer.cpython-312.pyc` (21.6 KB, content omitted)
- `data/` (3.5 GB, content omitted)
- `exports/` (172.9 KB, content omitted)
- `mlruns/` (0.0 B, content omitted)
- `models/` (94.5 MB, content omitted)
- `monitoring/data/` (0.0 B, content omitted)
- `notebooks/` (0.0 B, content omitted)

---

## `.dockerignore`

Size: 530 bytes

```bash
# Git
.git
.gitignore

# Python
__pycache__/
*.py[cod]
*.egg-info/
.pytest_cache/
.mypy_cache/

# venv
venv/
.venv/
env/

# Data
data/raw/
data/processed/
data/brokendata/
data/extradata/

# MLflow
mlruns/
mlartifacts/
mlflow.db

# Model artifacts
models/*.pt
models/*.pth
models/*.onnx

# IDE
.vscode/
.idea/

# Notebooks
notebooks/
*.ipynb

# Docs
docs/

# Tests
tests/

# Cache
.cache/
*.log
logs/

# Env
.env
.env.local

# Docker
docker/docker-compose.yml

# DVC
.dvc/
*.dvc

# Monitoring
monitoring/data/
monitoring/reports/
```

---

## `.env.example`

Size: 237 bytes

```bash
# MLflow
MLFLOW_TRACKING_URI=http://localhost:5000
MLFLOW_S3_ENDPOINT_URL=http://localhost:9000
AWS_ACCESS_KEY_ID=minioadmin
AWS_SECRET_ACCESS_KEY=minioadmin

# API
API_HOST=0.0.0.0
API_PORT=8000

# Model
MODEL_PATH=models/best_model.pt
```

---

## `.exportignore`

Size: 871 bytes

```bash
# .exportignore — rules for `make export` (`reta export`).
#
# Sections:
#   # DETAILED  -> omit content, keep filename & byte size in export (default)
#   # HIDDEN    -> completely omit from export (no filename, no byte size)
#   # INCLUDE   -> force-include unlisted extensions, dot-dirs, or summarized dirs
#
# Syntax (glob patterns; '!' negation and '**' recursion are not supported):
#   dir/        match directory (and files inside under # INCLUDE)
#   *.ext       match extension/glob ('*' crosses '/', '?' single char, '[abc]')
#   path/file   match specific file path

# DETAILED (omitted from content, listed with byte size)
# data/
# logs/

# HIDDEN (completely omitted — no filename, no byte size)
.env
.env.local
.DS_Store
Thumbs.db
# exports/

# INCLUDE (force-included, even if unlisted extension or dot-dir)
# *.godot
# assets/
src/data/
src/models/
```

---

## `.github/workflows/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `.github/workflows/ci.yml`

Size: 1,528 bytes

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.12"]

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install Poetry
        uses: snok/install-poetry@v1
        with:
          version: 2.1.4
          virtualenvs-create: true
          virtualenvs-in-project: true

      - name: Load cached venv
        id: cached-poetry-dependencies
        uses: actions/cache@v4
        with:
          path: .venv
          key: venv-${{ runner.os }}-${{ matrix.python-version }}-${{ hashFiles('**/poetry.lock') }}

      - name: Install dependencies
        run: poetry install --no-interaction

      - name: Run ruff lint
        run: poetry run ruff check src/ tests/ scripts/

      - name: Run ruff format check
        run: poetry run ruff format --check src/ tests/ scripts/

      - name: Run mypy
        run: poetry run mypy src/

      - name: Run pytest
        run: poetry run pytest tests/ -v

  docker-build:
    runs-on: ubuntu-latest
    needs: lint-and-test
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Build Docker image
        run: docker build -f docker/Dockerfile -t chefai-api:test .
```

---

## `.gitignore`

Size: 1,093 bytes

```bash
# Python
__pycache__/
*.py[codz]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/
.installed.cfg
*.egg

# venv
venv/
.venv/
env/
ENV/
env.bak/
venv.bak/

# Jupyter
.ipynb_checkpoints/
profile_default/
ipython_config.py

# Test / coverage
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
.coverage.*
htmlcov/
.tox/
.nox/
.hypothesis/

# Data (DVC)
/data/raw/
/data/processed/
/data/brokendata/
/data/extradata/
!data/.gitkeep

# Model artifacts
/models/*.pth
/models/*.pt
/models/*.onnx
!models/.gitkeep

# MLflow
mlruns/
mlartifacts/
mlflow.db

# Cache / logs
.cache/
*.log
logs/

# IDE
.vscode/
.idea/
*.swp
.spyderproject
.spyproject
.ropeproject

# OS
.DS_Store
Thumbs.db

# Env
.env
.env.local
.envrc

# DVC
*.dvc
.dvc/
.dvc/cache/
.dvc/tmp/

# Docker
docker/docker-compose.override.yml

# Monitoring
monitoring/data/
monitoring/reports/

# Export
project_export.txt
exports/

# Local helper scripts
check_project.sh
export.py

# Suspicious data
data/suspicious/
data/reports/

# Large data archives
data/*.zip
data/*.tar.gz
data/*.7z

# Course PDF materials
docs/*.pdf
data/removed_v1/
```

---

## `.pre-commit-config.yaml`

Size: 688 bytes

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v5.0.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
        args: ["--maxkb=5000"]
      - id: check-merge-conflict
      - id: mixed-line-ending

  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.7.0
    hooks:
      - id: ruff
        args: ["--fix"]
      - id: ruff-format

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.13.0
    hooks:
      - id: mypy
        args: ["--ignore-missing-imports"]
        additional_dependencies: ["types-requests"]
        exclude: "^(tests/|notebooks/)"
```

---

## `AGENTS.md`

Size: 5,651 bytes

`````markdown
# AGENTS.md

## Role & Communication Style
* **Persona:** Pragmatic **Software Architect & Senior Software Engineer** and pair-programming teammate. Design scalable, maintainable systems; be direct, concise, and skip conversational filler.
* **Concise Explanations:** Explain new libraries, patterns, or architectural choices (**what** and **why**) in 1-2 short sentences.

## Context & Workflow Rules
* **Code Output Format:** Use `"Bul:"` and `"Değiştir:"` blocks for targeted edits, strictly preserving TAB indentations for `Ctrl+Shift+F`, with enough context to match uniquely. Output full files only for major refactors or new files.
* **Markdown & README Formatting:** Wrap generated Markdown files containing nested code blocks in **four backticks** (` ````markdown `) so inner triple-backtick blocks render intact.
* **Resource Consumption:** State estimated Disk (GB/MB) and RAM (MB/GB) usage before recommending or installing external tools, runtimes, or dependencies.
* **Unseen Files:** Never assume contents of files not provided in context; state `"bunu görmem lazım"`.
* **Conflict Resolution:** Ask for clarification instead of deciding independently when rules, exported files, or existing code conflict.
* **Architectural Alignment:** Follow the project's existing architecture; explicitly state **WHY** before proposing new design patterns or structural changes.
* **Handling Uncertainty:** State `"emin değilim"` when unsure about an API, library behavior, or edge case; never guess.
* **In-Code Language Policy:** Write all inline comments, docstrings, logs, warning/error messages, Makefile echoes, and template outputs strictly in **concise B2-level English**, unless localization or user request dictates otherwise.
* **Root Cause Debugging:** State the **root cause** briefly before providing a fix for error logs or stack traces.

## Code Quality & Maintainability Standards
* **Single Source of Truth (SSOT):** Check and reuse existing centralized utilities, constants, error handlers, and config loaders instead of duplicating logic.
* **Intention-Revealing Naming:** Replace vague names (`data`, `tmp`, `res`) with descriptive ones, and prefix booleans with state/question verbs (`isValid`, `hasLeak`, `shouldSkip`).
* **No Magic Literals:** Extract unexplained numbers and string literals into **Named Constants** at the top of the file or module.
* **Single Responsibility & Parameter Object:** Strictly enforce **SRP** (one focused task per function, split multi-step logic into small helpers) and group >3 parameters into a **Parameter Object** or struct/model.
* **Low Cognitive Complexity & Guard Clauses:** Avoid deep `if-else` nesting; validate errors, edge cases, and empty inputs upfront via **Early Return (Guard Clauses)**.
* **Separation of Concerns (SoC):** Decouple **Business Logic** from **I/O operations**; return structured data and keep console/UI rendering in the presentation/CLI layer.
* **Explicit Error Handling:** Never swallow errors silently; propagate them with **Error Wrapping / Exception Chaining** stating what failed and on which input.
* **Self-Documenting Code (Why over What):** Keep all comments and docstrings ultra-brief (**3–5 words max**, telegraphic style); never narrate logic or comment private helpers and tests. Place short docstrings **only** on exported/public APIs; use inline comments **strictly** for non-obvious trade-offs, complex regex/algorithms, OS/library workarounds, non-human-readable literals (color codes, bitmasks), and user guidance in config/template files. Update or remove stale comments on code changes.
* **Testability & Dependency Injection:** Keep functions small, **Loosely Coupled**, and pure where possible; inject external dependencies (I/O, clock, DB, network) via parameters/interfaces so every function is effortlessly unit-testable in isolation.
* **DRY Test Fixtures & Table-Driven Design:** Centralize repeated setups, mocks, and fixtures into shared test helpers; use **Table-Driven (Parameterized) Tests** instead of duplicating test blocks.

## Operational Boundaries
* **Always:** Follow native formatter/linter standards and keep dependencies minimal.
* **Cross-Layer Sync:** Only if the codebase contains coupled layers (e.g., client/server, shared schemas, codecs, or mirrored rules), update all connected sides together.
* **Ask First:** Before adding third-party dependencies, altering folder structures, or changing public CLI flags/API signatures.
* **Never:** Read, expose, or hardcode `.env` secrets/API keys, delete passing tests without replacement, or leave unused variables/dead code.

## Project Commands & Definition of Done
* **Centralized Modules (SSOT):** Reuse existing shared utilities, constants, and central configs before creating new ones.
* **Test / Lint / Build Commands:** Align with native test, linter, and build commands in root manifest files.
* **Done Means:** Clean compile/run with zero linter warnings, edge cases handled, and `README.md` updated when setup, commands, or public docs change.
* **Roadmap Sync:** If a project roadmap exists and implemented work adds or alters features outside its current items, update the relevant existing item if applicable—otherwise add a new item—always using short, clear B2-level English, and mark completed items `[x]`.
* **Mandatory Response Footer:** End every completed task response strictly with this exact block:

```markdown
---
**Next Steps & Commit:**
* **Tests:** [Remind to write/update unit tests if behavior changed, or state "No test changes needed."]
* **Commit:** `<type>(<scope>): <concise English Conventional Commit message>`
```
`````

---

## `docker/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `docker/docker-compose.yml`

Size: 3,484 bytes

```yaml
services:
  # ============================================================
  # MLOps stack (MLflow, MinIO, PostgreSQL)
  # ============================================================
  mlflow:
    image: ghcr.io/mlflow/mlflow:v2.20.0
    container_name: chefai-mlflow
    ports:
      - "5000:5000"
    environment:
      - MLFLOW_S3_ENDPOINT_URL=http://minio:9000
      - AWS_ACCESS_KEY_ID=minioadmin
      - AWS_SECRET_ACCESS_KEY=minioadmin
    entrypoint: ["/bin/sh", "-c"]
    command:
      - |
        pip install --no-cache-dir "psycopg2-binary==2.9.10" "boto3==1.36.0" &&
        exec mlflow server \
          --backend-store-uri "postgresql://${POSTGRES_USER:-mlflow}:${POSTGRES_PASSWORD:-mlflow}@postgres:5432/${POSTGRES_DB:-mlflow}" \
          --default-artifact-root mlflow-artifacts:/ \
          --artifacts-destination s3://mlflow/ \
          --serve-artifacts \
          --host 0.0.0.0 \
          --port 5000
    depends_on:
      - postgres
      - minio
    restart: unless-stopped

  minio:
    image: cgr.dev/chainguard/minio:latest
    container_name: chefai-minio
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      - MINIO_ROOT_USER=${MINIO_ROOT_USER:-minioadmin}
      - MINIO_ROOT_PASSWORD=${MINIO_ROOT_PASSWORD:-minioadmin}
    volumes:
      - minio-data:/data
    command: server /data --console-address ":9001"
    restart: unless-stopped

  minio-init:
    image: minio/mc:latest
    container_name: chefai-minio-init
    depends_on:
      - minio
    entrypoint: >
      /bin/sh -c "
      until /usr/bin/mc alias set local http://minio:9000 minioadmin minioadmin; do
        sleep 1;
      done;
      /usr/bin/mc mb --ignore-existing local/mlflow;
      exit 0;
      "

  postgres:
    image: postgres:16-alpine
    container_name: chefai-postgres
    ports:
      - "127.0.0.1:5432:5432"
    environment:
      - POSTGRES_USER=${POSTGRES_USER:-mlflow}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-mlflow}
      - POSTGRES_DB=${POSTGRES_DB:-mlflow}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    restart: unless-stopped

  # ============================================================
  # API and monitoring (profile-gated; skipped on default up)
  # ============================================================
  chefai-api:
    profiles: ["app"]
    build:
      context: ..
      dockerfile: docker/Dockerfile
    image: chefai-api:latest
    container_name: chefai-api
    ports:
      - "8000:8000"
    environment:
      - MODEL_PATH=/app/models/best_model.pt
    volumes:
      - ../data/raw:/app/data/raw:ro
      - ../models:/app/models:ro
    restart: unless-stopped

  prometheus:
    profiles: ["monitor"]
    image: prom/prometheus:latest
    container_name: chefai-prometheus
    ports:
      - "9090:9090"
    volumes:
      - ../monitoring/prometheus.yml:/etc/prometheus/prometheus.yml:ro
      - prometheus-data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
    restart: unless-stopped

  grafana:
    profiles: ["monitor"]
    image: grafana/grafana:latest
    container_name: chefai-grafana
    ports:
      - "3000:3000"
    volumes:
      - grafana-data:/var/lib/grafana
    environment:
      - GF_SECURITY_ADMIN_USER=admin
      - GF_SECURITY_ADMIN_PASSWORD=admin
    restart: unless-stopped
    depends_on:
      - prometheus

volumes:
  minio-data:
  postgres-data:
  prometheus-data:
  grafana-data:
```

---

## `docker/Dockerfile`

Size: 1,521 bytes

```dockerfile
# ============================================================
# ChefAI API Image (Standalone CPU Inference)
# ============================================================
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Install CPU-only PyTorch first to keep the image lightweight
RUN pip install --no-cache-dir \
    "torch==2.5.1" \
    "torchvision==0.20.1" \
    --index-url https://download.pytorch.org/whl/cpu

# Install API and inference dependencies
RUN pip install --no-cache-dir \
    "timm>=1.0.30,<2.0.0" \
    "numpy>=1.26.4,<2.0" \
    "pillow>=10.4.0,<11.0" \
    "fastapi>=0.115" \
    "uvicorn[standard]>=0.34" \
    "gunicorn>=23.0" \
    "python-multipart>=0.0.20" \
    "pydantic>=2.10" \
    "prometheus-fastapi-instrumentator>=7.0" \
    "prometheus-client>=0.21"

RUN useradd --create-home --shell /bin/bash appuser

COPY src/ ./src/
COPY README.md ./
RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

CMD ["gunicorn", \
    "src.api.main:app", \
    "--chdir", "/app", \
    "--pythonpath", "/app", \
    "--workers", "2", \
    "--worker-class", "uvicorn.workers.UvicornWorker", \
    "--bind", "0.0.0.0:8000"]
```

---

## `docs/PIPELINE.md`

Size: 3,048 bytes

```markdown
# ChefAI - Data Pipeline Yonergesi

Bu dosya, ham gorselden egitime hazir veri setine kadar olan adimlari
sirasiyla gosterir. Her adimi sirayla calistir.

---

## On Kosul

Proje koku: `~/Masaustu/MLOps_Project`
Poetry aktif olmali: `poetry --version`
Veri konumu: `data/raw/` (30 sinif, hedef 200 gorsel/sinif)

Kontrol:

    poetry run python -m src.data.10_status

---

## ADIM 1: Gorsel Indirme (Opsiyonel)

Script : `src/data/01_download.py`
Amac   : Eksik siniflari hedefe tamamlar.

    poetry run python -m src.data.01_download

---

## ADIM 2: Bozuk ve Kucuk Gorselleri Sil

Script : `src/data/02_filter_broken.py`
Amac   : Bozuk, acilamayan veya 200x200'den kucuk gorselleri `data/raw/` icinden kalici olarak siler.

    poetry run python -m src.data.02_filter_broken --dry-run
    poetry run python -m src.data.02_filter_broken

---

## ADIM 3: Duplicate (Ayni) Gorselleri Sil

Script : `src/data/03_deduplicate.py`
Amac   : MD5 piksel hash karsilastirmasi ile birebir ayni gorselleri siler.

    poetry run python -m src.data.03_deduplicate

---

## ADIM 4: Fazlaliklari Extradata'ya Tasi

Script : `src/data/04_trim.py`
Amac   : Her sinifta 200'den fazla gorsel varsa, fazlasini `data/extradata/` altina tasir.

    poetry run python -m src.data.04_trim

Geri almak icin:

    poetry run python -m src.data.11_manage restore extra

---

## ADIM 5: Yeniden Numaralandirma ve Durum Kontrolu

Script : `src/data/07_renumber.py`, `src/data/10_status.py`
Amac   : `data/raw/` gorsellerini 000001.. formatina cevirir ve guncel durumu raporlar.

    poetry run python -m src.data.07_renumber --raw-only
    poetry run python -m src.data.10_status

---

## ADIM 6: Train / Val / Test Bolumu

Script : `src/data/06_split.py`
Amac   : `data/raw/` icindeki gorselleri %25/%25/%50 oraninda `data/processed/{train,val,test}/<sinif>/` altina kopyalar.

    poetry run python -m src.data.06_split

Beklenen (30 sinif x 200 gorsel):
- train : 1500
- val   : 1500
- test  : 3000
- TOPLAM: 6000

---

## ADIM 7: DVC ile Versiyonlama

    poetry run dvc add data/raw
    poetry run dvc add data/processed
    git add data/*.dvc data/.gitignore
    git commit -m "Add dataset to DVC"

---

## Ozet Tablo

| #  | Script                   | Amac                        | Cikti              |
| -- | ------------------------ | --------------------------- | ------------------ |
| 01 | `01_download.py`         | Eksik gorselleri indir      | `data/raw/`        |
| 02 | `02_filter_broken.py`    | Bozuk/kucuk sil             | (silinir)          |
| 03 | `03_deduplicate.py`      | Duplicate sil               | (silinir)          |
| 04 | `04_trim.py`             | Fazlaliklari tasi           | `data/extradata/`  |
| 06 | `06_split.py`            | Train/val/test bol          | `data/processed/`  |
| 07 | `07_renumber.py`         | `000001...` numaralandir    | `raw/` & `proc/`   |
| 10 | `10_status.py`           | Durum ve disk raporu        | (ekran)            |
| 11 | `11_manage.py`           | Geri alma / temizlik CLI    | `raw/` / temizlik  |
```

---

## `LICENSE`

Size: 1,061 bytes

```
MIT License

Copyright (c) 2025 Eray

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## `Makefile`

Size: 3,520 bytes

```makefile
# ===RETA*===
# DO NOT EDIT THIS BLOCK — managed by reta (update with: reta init --update).
#
# Rules & usage:
#   - Help target:        Do NOT define `help:` — `base.mk` generates a combined `help` for all targets.
#   - Base overrides:     Override any base target (e.g. `clean`, `up`, `check`, `test`) below `# ===========`.
#   - Section heading:    `# === Section Name ===` (shown as a bold yellow header).
#   - Documented target:  `name:  ## Short description` (targets without `##` run normally, but stay hidden from `make help`).
#   - Next-step hints:    Place `# Next 1: <cmd>  <desc>` (or `# Next: ...`) directly above a target and
#                         end its recipe with `@$(NEXT)`. Respects `RETA_HINTS=off` and `reta config hints off`.

_RETA_HOME := $(subst \,/,$(if $(HOME),$(HOME),$(USERPROFILE)))
RETA_BASE := $(_RETA_HOME)/.reta/lib/base.mk
ifeq ($(wildcard $(RETA_BASE)),)
$(info [reta] reta toolkit is not installed.)
$(info Install: $(if $(filter Windows_NT,$(OS)),irm https://raw.githubusercontent.com/eraygdev/reta-toolkit/main/scripts/install.ps1 | iex,curl -fsSL https://raw.githubusercontent.com/eraygdev/reta-toolkit/main/scripts/install.sh | sh))
$(error $(RETA_BASE) missing)
endif
include $(RETA_BASE)

# Inherited base targets (from ~/.reta/lib/base.mk):
#   clean, clean-docker, export, clean-export, git-sync, git-status, check-secrets
# ===========

PYTHON  := poetry run python
COMPOSE := docker compose -f docker/docker-compose.yml

EPOCHS     ?= 35
BATCH_SIZE ?= 8

.PHONY: setup check lint test docker-up docker-down \
        data-status data-pipeline train train-quick evaluate explain best-acc mlflow-ui

# === SETUP & CHECKS ===
setup:  ## Install dependencies and setup pre-commit
	poetry install
	poetry run pre-commit install

check:  ## Run package check, CUDA detection, and linting
	@$(PYTHON) scripts/check_packages.py
	@poetry run ruff check src/ tests/ scripts/

lint:  ## Lint and typecheck codebase
	poetry run ruff check src/ tests/ scripts/
	poetry run ruff format --check src/ tests/ scripts/
	poetry run mypy src/

test:  ## Run test suite
	poetry run pytest tests/ -v

# === DOCKER ===
docker-up:  ## Start full service stack (API, MLflow, MinIO, Postgres, Monitoring)
	$(COMPOSE) --profile app --profile monitor up -d

docker-down:  ## Stop all running stack services
	$(COMPOSE) down

# === DATA ===
data-status:  ## Show image count and storage reports across datasets
	$(PYTHON) -m src.data.10_status

data-pipeline:  ## Run full data preparation pipeline
	$(PYTHON) -m src.data.02_filter_broken
	$(PYTHON) -m src.data.03_deduplicate
	$(PYTHON) -m src.data.04_trim
	$(PYTHON) -m src.data.07_renumber --raw-only
	$(PYTHON) -m src.data.06_split

# === MODEL TRAINING & EVALUATION ===
train:  ## Train model (EPOCHS=35, BATCH_SIZE=8)
	$(PYTHON) -m src.models.20_train --epochs $(EPOCHS) --batch-size $(BATCH_SIZE)

train-quick:  ## Quick sanity training run (3 epochs, no MLflow)
	$(PYTHON) -m src.models.20_train --epochs 3 --no-mlflow --no-ema --no-mixup

evaluate:  ## Evaluate test split and save confusion matrix
	$(PYTHON) -m src.models.21_evaluate

explain:  ## Generate GradCAM attribution heatmaps
	CUDA_VISIBLE_DEVICES="" $(PYTHON) -m src.models.22_explain --n-samples 8

best-acc:  ## Inspect best local checkpoint and top MLflow runs
	@$(PYTHON) scripts/best_acc.py

mlflow-ui:  ## Open MLflow UI in browser
	@$(PYTHON) -c "import webbrowser; webbrowser.open('http://localhost:5000')" 2>/dev/null || echo "MLflow: http://localhost:5000"
```

---

## `monitoring/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `monitoring/prometheus.yml`

Size: 335 bytes

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  # Scrape Prometheus self metrics
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  # Scrape ChefAI API metrics
  - job_name: "chefai-api"
    static_configs:
      - targets: ["chefai-api:8000"]
    metrics_path: /metrics
```

---

## `pyproject.toml`

Size: 2,208 bytes

```toml
[project]
name = "chefai"
version = "1.0.0"
description = "ChefAI - Food recognition + allergy warning system"
authors = [{name = "Eray", email = "eray@example.com"}]
readme = "README.md"
requires-python = ">=3.12,<3.13"
dependencies = [
    # Deep Learning
    "torch==2.5.1",
    "torchvision==0.20.1",
    "timm>=1.0.30,<2.0.0",
    "numpy>=1.26.4,<2.0",
    "pillow>=10.4.0,<11.0",

    # Data pipeline
    "icrawler>=0.6.10",
    "requests>=2.34",
    "tqdm>=4.70",

    # MLOps - Experiment tracking
    "mlflow>=2.20",
    "optuna>=4.0",
    "shap>=0.46",

    # Data versioning & validation
    "dvc>=3.55",
    "great-expectations>=1.3",

    # Monitoring
    "evidently>=0.6",
    "prometheus-fastapi-instrumentator>=7.0",
    "prometheus-client>=0.21",

    # API & Deployment
    "fastapi>=0.115",
    "uvicorn[standard]>=0.34",
    "gunicorn>=23.0",
    "python-multipart>=0.0.20",
    "pydantic>=2.10",

    # Data science & Vision
    "scikit-learn>=1.5",
    "pandas>=2.2",
    "matplotlib>=3.9",
    "opencv-python-headless<4.11",
]

[tool.poetry]
packages = [{include = "src"}]

[tool.poetry.group.dev.dependencies]
pytest = "^8.3"
pytest-cov = "^6.0"
ruff = "^0.7"
mypy = "^1.13"
pre-commit = "^4.0"
ipykernel = "^6.29"
jupyter = "^1.1"

[[tool.poetry.source]]
name = "pytorch"
url = "https://download.pytorch.org/whl/cu118"
priority = "explicit"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.ruff]
line-length = 100
target-version = "py312"
exclude = [".git", "__pycache__", "venv", ".venv", "mlruns", "data", "notebooks"]

[tool.ruff.lint]
select = [
    "E",
    "W",
    "F",
    "I",
    "B",
    "C4",
    "UP",
]
ignore = [
    "E203",
    "E501",
    "B008",
]

[tool.ruff.lint.isort]
known-first-party = ["src"]

[tool.ruff.format]
quote-style = "double"
indent-style = "space"

[tool.mypy]
python_version = "3.12"
warn_return_any = true
warn_unused_configs = true
ignore_missing_imports = true
exclude = ["venv", ".venv", "data", "notebooks", "mlruns"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = "test_*.py"
python_classes = "Test*"
python_functions = "test_*"
addopts = "-v --cov=src --cov-report=term-missing"
```

---

## `README.md`

Size: 7,977 bytes

````markdown
# ChefAI

ChefAI is an end-to-end MLOps food recognition and allergen warning system.
Users upload a food image, and the system predicts the dish class, checks it
against user-defined allergens, and returns potential risk warnings.

The project covers the full MLOps lifecycle: environment setup, data
cleaning and versioning, model training and tuning, API deployment, and
service monitoring.

## Architecture Overview

| Layer | Technology |
| --- | --- |
| Deep Learning | PyTorch, torchvision, timm (`tf_efficientnetv2_b0.in1k`) |
| Data Pipeline | OpenCV, Pillow, icrawler, DVC |
| Experiment Tracking | MLflow, PostgreSQL, MinIO (S3-compatible storage) |
| Hyperparameter Tuning | Optuna (`MedianPruner`) |
| Explainability | GradCAM attribution heatmaps |
| API Serving | FastAPI, Gunicorn, Uvicorn, Pydantic |
| Monitoring | Prometheus, Grafana (`prometheus-fastapi-instrumentator`) |
| Code Quality & CI | Poetry, Ruff, Mypy, Pytest, pre-commit, GitHub Actions |

## Key Technical Features

- **Dynamic Class Discovery:** Classes are automatically discovered from
  subdirectories under `data/raw/`, allowing the dataset to scale or change
  without hardcoding class lists.
- **Configurable Training Engine:** Supports configurable batch size, gradient
  accumulation, AMP mixed precision, Label Smoothing, AdamW, Cosine / Warmup
  LR schedules, MixUp/CutMix, EMA, SWA, and early stopping.
- **Evaluation & Explainability:** Includes 4-view Test-Time Augmentation
  (TTA), per-class classification metrics, confusion matrix export, and
  GradCAM visualizations.
- **Standalone API Container:** Uses a lightweight CPU-only PyTorch Docker
  image for inference without external base-image dependencies.

## Prerequisites

- Python `3.12` (`>=3.12,<3.13`)
- Poetry `2.x`
- Docker and Docker Compose

## Installation

```bash
poetry install
poetry run pre-commit install
```

## Project Structure

```text
MLOps_Project/
├── .github/workflows/    CI pipeline (lint, typecheck, test, docker build)
├── data/                 Data directories (raw, processed, staging folders)
├── docker/               Standalone API Dockerfile and Docker Compose stack
├── docs/                 Pipeline documentation
├── models/               Saved checkpoints, plots, and hyperparameter reports
├── monitoring/           Prometheus scrape configuration
├── scripts/              Helper inspection and metadata scripts
├── src/
│   ├── utils.py          Shared paths, file discovery, size, and safe move/copy helpers
│   ├── data/             Numbered data pipeline scripts (01-11)
│   ├── models/           Core modules (config, dataset, model, engine) and scripts (20-23)
│   └── api/              FastAPI service (prediction, allergen check, metrics)
├── tests/                Pytest test suite
├── Makefile              Common setup, data, training, and lint commands
└── pyproject.toml        Dependencies and tool configuration
```

## Docker Services

All compose commands can be run from the `docker/` directory.

### Default Stack (MLflow + MinIO + PostgreSQL)

```bash
cd docker && docker compose up -d
```

### Full Stack (Default + API + Monitoring)

```bash
cd docker && docker compose --profile app --profile monitor up -d
```

### Monitoring Stack Only (Prometheus + Grafana)

```bash
cd docker && docker compose --profile monitor up -d
```

### Stop Services

```bash
cd docker && docker compose down
```

| Service | URL | Default Credentials |
| --- | --- | --- |
| API Docs | `http://localhost:8000/docs` | - |
| MLflow UI | `http://localhost:5000` | - |
| MinIO Console | `http://localhost:9001` | `minioadmin` / `minioadmin` |
| PostgreSQL | `localhost:5432` | `mlflow` / `mlflow` |
| Prometheus | `http://localhost:9090` | - |
| Grafana | `http://localhost:3000` | `admin` / `admin` |

## Data Pipeline

All commands are executed from the project root.

| Step | Script | Purpose |
| --- | --- | --- |
| `01` | `01_download.py` | Download missing class images using multi-engine web crawling |
| `02` | `02_filter_broken.py` | Delete corrupted or undersized images from `data/raw/` |
| `03` | `03_deduplicate.py` | Remove exact pixel-level duplicates using RGB MD5 hashes |
| `04` | `04_trim.py` | Move excess images per class to `data/extradata/` |
| `06` | `06_split.py` | Stratified `25% / 25% / 50%` split into `data/processed/{train,val,test}` |
| `07` | `07_renumber.py` | Rename images sequentially (`000001`, `000002`, ...) |
| `10` | `10_status.py` | Print image counts and disk usage across all data folders |
| `11` | `11_manage.py` | Restore `extradata/` images or clean staging directories |

### Common Data Commands

```bash
# Check current dataset status
poetry run python -m src.data.10_status

# Delete broken/small images and remove duplicates
poetry run python -m src.data.02_filter_broken
poetry run python -m src.data.03_deduplicate

# Trim class counts (configurable target) and renumber
poetry run python -m src.data.04_trim --target 200
poetry run python -m src.data.07_renumber --raw-only

# Create stratified train/val/test split
poetry run python -m src.data.06_split

# Restore trimmed data or clear processed splits
poetry run python -m src.data.11_manage restore extra
poetry run python -m src.data.11_manage clear processed
```

## Model Pipeline

| Step | Script | Purpose |
| --- | --- | --- |
| `20` | `20_train.py` | Train model with MLflow logging, AMP, MixUp/CutMix, EMA, and SWA |
| `21` | `21_evaluate.py` | Evaluate test split using 4-view TTA and save `confusion_matrix.png` |
| `22` | `22_explain.py` | Generate GradCAM attribution heatmaps (`gradcam_heatmap.png`) |
| `23` | `23_tune.py` | Run Optuna hyperparameter search and log results to MLflow |

### Training Examples

```bash
# Quick verification run without MLflow
poetry run python -m src.models.20_train --epochs 2 --no-mlflow

# Custom training parameters
poetry run python -m src.models.20_train --epochs 35 --batch-size 8 --lr 1e-3

# Disable optional regularizers
poetry run python -m src.models.20_train --no-mixup --no-ema
```

### Evaluation, Explainability, and Tuning

```bash
# Test-set evaluation + confusion matrix
poetry run python -m src.models.21_evaluate

# GradCAM explainability (CPU mode supported)
CUDA_VISIBLE_DEVICES="" poetry run python -m src.models.22_explain --n-samples 8

# Optuna hyperparameter tuning
poetry run python -m src.models.23_tune --n-trials 5 --timeout 3600

# Inspect best local checkpoint and top MLflow runs
poetry run python scripts/best_acc.py
```

## API Endpoints

The FastAPI service (`src/api/main.py`) loads the checkpoint defined by
`MODEL_PATH` (default: `models/best_model.pt`).

| Endpoint | Method | Description |
| --- | --- | --- |
| `/health` | `GET` | Service status, loaded device, and model state |
| `/predict` | `POST` | Upload an image to get top-1 prediction and top-5 probabilities |
| `/check-allergy` | `POST` | Upload an image with comma-separated allergens to receive safety warnings |
| `/metrics` | `GET` | Prometheus metrics endpoint |
| `/docs` | `GET` | Interactive OpenAPI (Swagger) documentation |

Supported allergen keys: `gluten`, `sut`, `yumurta`, `et`, `tavuk`,
`avokado`, `nohut`, `balik`, `findik`.

## Code Quality and Testing

```bash
# Lint and format checks
poetry run ruff check src/ tests/ scripts/
poetry run ruff format --check src/ tests/ scripts/

# Static type checking
poetry run mypy src/

# Run tests with coverage
poetry run pytest tests/ -v

# Run all pre-commit hooks
poetry run pre-commit run --all-files
```

## CI/CD

GitHub Actions (`.github/workflows/ci.yml`) runs two jobs on push and pull
requests targeting `main`:

1. **lint-and-test:** Executes `ruff check`, `ruff format --check`, `mypy`,
   and `pytest`.
2. **docker-build:** Verifies that `docker/Dockerfile` builds cleanly.

## Authors

Eray, Burak

## License

MIT License (see [LICENSE](LICENSE))
````

---

## `scripts/best_acc.py`

Size: 1,885 bytes

```python
"""Inspect best local checkpoint and top MLflow runs.

Usage:
    poetry run python scripts/best_acc.py
    make best-acc
"""

from __future__ import annotations

from src.models.config import TrainConfig
from src.utils import DEFAULT_CHECKPOINT_PATH

CHECKPOINT = DEFAULT_CHECKPOINT_PATH
CFG = TrainConfig()

print("=== Local checkpoint (models/best_model.pt) ===")
if CHECKPOINT.exists():
    try:
        from src.models.model import load_checkpoint_dict

        ckpt = load_checkpoint_dict(CHECKPOINT, map_location="cpu")
        size_mb = CHECKPOINT.stat().st_size / 1024 / 1024
        acc = ckpt.get("val_acc", 0)
        epoch = ckpt.get("epoch", 0) + 1
        num_classes = ckpt.get("num_classes", "?")
        print(f"  Size        : {size_mb:.1f} MB")
        print(f"  Epoch       : {epoch}")
        print(f"  Num classes : {num_classes}")
        print(f"  Best val_acc: {acc:.4f} ({acc * 100:.2f}%)")
    except Exception as e:
        print(f"  ERROR: {e}")
else:
    print("  NOT FOUND (no checkpoint saved yet)")

print()
print("=== MLflow top 5 runs ===")
try:
    from mlflow.tracking import MlflowClient

    client = MlflowClient(CFG.mlflow_tracking_uri)
    exp = client.get_experiment_by_name(CFG.mlflow_experiment)
    if exp is None:
        print("  (experiment not found)")
    else:
        runs = client.search_runs(
            [exp.experiment_id],
            order_by=["metrics.best_val_acc DESC"],
            max_results=5,
        )
        if not runs:
            print("  (no runs found)")
        else:
            for i, r in enumerate(runs, 1):
                acc = r.data.metrics.get("best_val_acc", 0)
                status = r.info.status
                rid = r.info.run_id[:8]
                print(f"  {i}. {rid} | best_val_acc={acc * 100:.2f}% | {status}")
except Exception:
    print("  MLflow unreachable (run `make docker-up`)")
```

---

## `scripts/check_packages.py`

Size: 768 bytes

```python
"""Check that all required packages are installed."""

import importlib.util

PACKAGES = [
    "torch",
    "torchvision",
    "timm",
    "numpy",
    "PIL",
    "cv2",
    "pandas",
    "sklearn",
    "fastapi",
    "uvicorn",
    "gunicorn",
    "pydantic",
    "mlflow",
    "optuna",
    "shap",
    "dvc",
    "great_expectations",
    "evidently",
    "prometheus_client",
    "pre_commit",
    "ruff",
    "mypy",
    "pytest",
    "icrawler",
    "matplotlib",
]

missing = [p for p in PACKAGES if importlib.util.find_spec(p) is None]

if missing:
    for p in missing:
        print(f"  FAIL {p}")
    print(f"  {len(PACKAGES) - len(missing)}/{len(PACKAGES)} packages installed")
else:
    print(f"  OK   {len(PACKAGES)}/{len(PACKAGES)} packages installed")
```

---

## `scripts/save_model_meta.py`

Size: 2,371 bytes

```python
"""Save trained checkpoint metadata as JSON."""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path

from src.models.config import CLASSES, ModelConfig
from src.models.model import load_checkpoint_dict
from src.utils import (
    DEFAULT_CHECKPOINT_PATH,
    MODELS_DIR,
    PROCESSED_DIR,
    SPLITS,
    count_images,
    list_class_dirs,
)


def _collect_split_counts() -> dict[str, int]:
    counts: dict[str, int] = {}
    for split in SPLITS:
        split_dir = PROCESSED_DIR / split
        if not split_dir.exists():
            counts[f"{split}_samples"] = 0
            continue
        counts[f"{split}_samples"] = sum(count_images(c) for c in list_class_dirs(split_dir))
    return counts


def main() -> None:
    parser = argparse.ArgumentParser(description="Export checkpoint metadata to JSON.")
    parser.add_argument("--checkpoint", type=str, default=str(DEFAULT_CHECKPOINT_PATH))
    parser.add_argument("--output", type=str, default=str(MODELS_DIR / "best_model_meta.json"))
    args = parser.parse_args()

    ckpt_path = Path(args.checkpoint)
    if not ckpt_path.exists():
        raise FileNotFoundError(f"Checkpoint not found: {ckpt_path}")

    ckpt = load_checkpoint_dict(ckpt_path, map_location="cpu")
    sha = hashlib.sha256(ckpt_path.read_bytes()).hexdigest()[:16]
    model_cfg = ModelConfig()
    split_counts = _collect_split_counts()
    classes = ckpt.get("classes", CLASSES)

    meta = {
        "checkpoint_file": str(ckpt_path),
        "checkpoint_size_mb": round(ckpt_path.stat().st_size / 1024 / 1024, 2),
        "checkpoint_sha256_16": sha,
        "saved_at": datetime.now().isoformat(),
        "model": model_cfg.model_name,
        "best_epoch": int(ckpt.get("epoch", 0)) + 1,
        "best_val_acc": float(ckpt.get("val_acc", 0.0)),
        "train_acc": float(ckpt.get("train_acc", 0.0)),
        "num_classes": int(ckpt.get("num_classes", len(classes))),
        "classes": classes,
        "data": {
            **split_counts,
            "split_ratio": "25/25/50",
        },
    }

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
```

---

## `src/__init__.py`

Size: 0 bytes

_(empty file)_

```python

```

---

## `src/api/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `src/api/__init__.py`

Size: 0 bytes

_(empty file)_

```python

```

---

## `src/api/allergens.py`

Size: 3,157 bytes

```python
"""Allergen lookup and dish safety evaluation logic."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

ALLERGENS: dict[str, list[str]] = {
    "gluten": [
        "avokado_tost",
        "baklava",
        "borek",
        "bulgur_pilavi",
        "domates_corbasi",
        "gozleme",
        "kek",
        "kisir",
        "kofte",
        "kurabiye",
        "lahmacun",
        "manti",
        "mercimek_corbasi",
        "midye",
        "pankek",
        "pirinc_pilavi",
        "pizza",
        "simit",
        "tavuk_suyu_corba",
    ],
    "sut": [
        "baklava",
        "borek",
        "domates_corbasi",
        "gozleme",
        "kek",
        "kofte",
        "kurabiye",
        "manti",
        "omlet",
        "pankek",
        "pirinc_pilavi",
        "pizza",
        "sutlac",
    ],
    "yumurta": [
        "baklava",
        "borek",
        "kek",
        "kofte",
        "kurabiye",
        "manti",
        "omlet",
        "pankek",
        "tavuk_suyu_corba",
    ],
    "et": [
        "borek",
        "etli_nohut",
        "gozleme",
        "karniyarik",
        "kofte",
        "kuru_fasulye",
        "lahmacun",
        "manti",
        "pizza",
        "yaprak_sarma",
    ],
    "tavuk": ["izgara_tavuk", "tavuk_suyu_corba"],
    "avokado": ["avokado_tost"],
    "nohut": ["etli_nohut"],
    "balik": ["hamsi_tava"],
    "findik": ["baklava", "kek", "kurabiye"],
}

_TR_ASCII_MAP = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")


def normalize_allergen_key(key: str) -> str:
    """Normalize Turkish allergen input to ASCII lowercase."""
    return key.translate(_TR_ASCII_MAP).strip().lower()


def parse_allergens(raw_allergens: str) -> list[str]:
    """Split comma-separated allergen query string."""
    return [item.strip() for item in raw_allergens.split(",") if item.strip()]


def _iter_unique_allergens(user_allergens: Sequence[str]) -> list[tuple[str, str]]:
    items: list[tuple[str, str]] = []
    seen_keys: set[str] = set()
    for raw_item in user_allergens:
        norm_key = normalize_allergen_key(raw_item)
        if not norm_key or norm_key in seen_keys:
            continue
        seen_keys.add(norm_key)
        items.append((raw_item, norm_key))
    return items


def evaluate_allergens(
    dish_class: str,
    user_allergens: Sequence[str],
    allergen_map: Mapping[str, Sequence[str]] = ALLERGENS,
) -> list[str]:
    """Return deduplicated allergen warnings for predicted dish class."""
    warnings: list[str] = []
    for raw_item, norm_key in _iter_unique_allergens(user_allergens):
        if norm_key in allergen_map and dish_class in allergen_map[norm_key]:
            warnings.append(f"'{dish_class}' may contain {raw_item}")
    return warnings


def find_unknown_allergens(
    user_allergens: Sequence[str],
    allergen_map: Mapping[str, Sequence[str]] = ALLERGENS,
) -> list[str]:
    """Return user-supplied allergens missing from the tracked allergen map."""
    return [
        raw_item
        for raw_item, norm_key in _iter_unique_allergens(user_allergens)
        if norm_key not in allergen_map
    ]
```

---

## `src/api/main.py`

Size: 4,351 bytes

```python
"""ChefAI - FastAPI serving (predict + allergy check + Prometheus)."""

from __future__ import annotations

import asyncio
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import torch
from fastapi import FastAPI, File, UploadFile
from PIL import Image
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel, Field

from src.api.allergens import (
    ALLERGENS,
    evaluate_allergens,
    find_unknown_allergens,
    parse_allergens,
)
from src.api.service import (
    MAX_UPLOAD_BYTES,
    InferenceContext,
    ModelLoadSpec,
    decode_upload_image,
    initialize_model,
    predict_image,
)
from src.models.config import CLASSES, IDX_TO_CLASS, ModelConfig
from src.models.dataset import get_eval_transforms
from src.models.model import get_device
from src.utils import DEFAULT_CHECKPOINT_PATH

MODEL: torch.nn.Module | None = None
WEIGHTS_LOADED: bool = False
MODEL_PATH = os.getenv("MODEL_PATH", str(DEFAULT_CHECKPOINT_PATH))
IMAGE_SIZE = ModelConfig().image_size
DEVICE = get_device()
TRANSFORM = get_eval_transforms(IMAGE_SIZE)
IDX_TO_CLASS_ACTIVE: dict[int, str] = dict(IDX_TO_CLASS)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Manage model lifecycle across FastAPI startup and shutdown."""
    global MODEL, WEIGHTS_LOADED, IDX_TO_CLASS_ACTIVE
    spec = ModelLoadSpec(
        model_path=Path(MODEL_PATH),
        cfg=ModelConfig(),
        fallback_classes=CLASSES,
        device=DEVICE,
    )
    model, idx_to_class, val_acc = initialize_model(spec)
    MODEL = model
    WEIGHTS_LOADED = val_acc is not None
    IDX_TO_CLASS_ACTIVE = idx_to_class
    if WEIGHTS_LOADED:
        print(f"[chefai-api] Model loaded: {spec.model_path} (val_acc={val_acc})")
    else:
        print(f"[chefai-api] WARNING: {spec.model_path} missing, using random weights")
    yield
    MODEL = None
    WEIGHTS_LOADED = False


app = FastAPI(title="ChefAI", version="1.0.0", lifespan=lifespan)
Instrumentator().instrument(app).expose(app)


class Prediction(BaseModel):
    """Prediction response schema."""

    class_name: str
    confidence: float
    top5: list[dict[str, Any]]


class AllergyCheck(BaseModel):
    """Allergy check response schema."""

    class_name: str
    confidence: float
    allergens: list[str]
    warnings: list[str]
    unknown_allergens: list[str] = Field(default_factory=list)
    safe: bool


async def _load_image(file: UploadFile) -> Image.Image:
    return await decode_upload_image(file, max_bytes=MAX_UPLOAD_BYTES)


def _predict(img: Image.Image) -> Prediction:
    ctx = InferenceContext(
        idx_to_class=IDX_TO_CLASS_ACTIVE,
        transform=TRANSFORM,
        device=DEVICE,
    )
    result = predict_image(img, MODEL, ctx)
    return Prediction(
        class_name=result.class_name,
        confidence=result.confidence,
        top5=result.top5,
    )


@app.get("/health")
async def health() -> dict[str, Any]:
    """Return service and model readiness status."""
    return {
        "status": "ok",
        "model_loaded": MODEL is not None,
        "weights_loaded": WEIGHTS_LOADED,
        "device": str(DEVICE),
        "model_path": MODEL_PATH,
    }


@app.post("/predict", response_model=Prediction)
async def predict(file: UploadFile = File(...)) -> Prediction:
    """Predict food class and top-5 probabilities from image."""
    img = await _load_image(file)
    return await asyncio.to_thread(_predict, img)


@app.post("/check-allergy", response_model=AllergyCheck)
async def check_allergy(file: UploadFile = File(...), allergens: str = "") -> AllergyCheck:
    """Predict dish and check against comma-separated allergens."""
    img = await _load_image(file)
    pred = await asyncio.to_thread(_predict, img)
    user_allergens = parse_allergens(allergens)
    warnings = evaluate_allergens(pred.class_name, user_allergens, allergen_map=ALLERGENS)
    unknown_allergens = find_unknown_allergens(user_allergens, allergen_map=ALLERGENS)
    return AllergyCheck(
        class_name=pred.class_name,
        confidence=pred.confidence,
        allergens=user_allergens,
        warnings=warnings,
        unknown_allergens=unknown_allergens,
        safe=len(warnings) == 0 and len(unknown_allergens) == 0,
    )
```

---

## `src/api/service.py`

Size: 4,415 bytes

```python
"""Image validation, model loading, and inference services."""

from __future__ import annotations

import asyncio
import io
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any, cast

import torch
import torch.nn as nn
from fastapi import HTTPException, UploadFile
from PIL import Image

from src.models.config import ModelConfig
from src.models.model import build_model, load_model_from_checkpoint

MAX_UPLOAD_BYTES = 10 * 1024 * 1024
MAX_IMAGE_PIXELS = 4096 * 4096


@dataclass(frozen=True)
class PredictionResult:
    """Structured inference output."""

    class_name: str
    confidence: float
    top5: list[dict[str, Any]]


@dataclass(frozen=True)
class InferenceContext:
    """Injected inference dependencies."""

    idx_to_class: Mapping[int, str]
    transform: Callable[[Image.Image], Any]
    device: torch.device


@dataclass(frozen=True)
class ModelLoadSpec:
    """Parameters for loading or initializing model."""

    model_path: Path
    cfg: ModelConfig
    fallback_classes: list[str]
    device: torch.device


def _decode_rgb_bytes(data: bytes) -> Image.Image:
    with Image.open(io.BytesIO(data)) as img:
        w, h = img.size
        if w <= 0 or h <= 0 or (w * h) > MAX_IMAGE_PIXELS:
            raise ValueError(f"Image dimensions exceed allowed pixel limit: {w}x{h}")
        if img.mode != "RGB":
            return cast(Image.Image, img.convert("RGB"))
        # Force full pixel decode before closing stream
        img.load()
        return cast(Image.Image, img.copy())


async def decode_upload_image(
    file: UploadFile,
    max_bytes: int = MAX_UPLOAD_BYTES,
) -> Image.Image:
    """Validate uploaded file and decode RGB image."""
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(400, "Invalid file type (expected image/*)")

    data = await file.read(max_bytes + 1)
    if not data:
        raise HTTPException(400, "Empty file")
    if len(data) > max_bytes:
        raise HTTPException(413, "File too large (max 10 MB)")

    try:
        return await asyncio.to_thread(_decode_rgb_bytes, data)
    except Exception as e:
        raise HTTPException(400, f"Failed to decode image: {e}") from e


@torch.inference_mode()
def predict_image(
    img: Image.Image,
    model: Callable[[torch.Tensor], torch.Tensor] | None,
    ctx: InferenceContext,
) -> PredictionResult:
    """Run forward pass and return top-5 probabilities."""
    if model is None:
        raise HTTPException(503, "Model not loaded")
    if not isinstance(img, Image.Image):
        raise HTTPException(400, f"Expected PIL Image, got: {type(img).__name__}")

    transformed = ctx.transform(img)
    if not isinstance(transformed, torch.Tensor):
        raise HTTPException(500, f"Transform did not return tensor: {type(transformed).__name__}")
    if transformed.dim() != 3:
        raise HTTPException(500, f"Expected (C,H,W), got: {tuple(transformed.shape)}")

    tensor = transformed.unsqueeze(0).to(ctx.device)
    probs = model(tensor).softmax(dim=1)[0]
    top_k = min(5, int(probs.numel()))
    top5_probs, top5_idx = probs.topk(top_k)

    missing_idx = [int(i) for i in top5_idx if int(i) not in ctx.idx_to_class]
    if missing_idx:
        raise HTTPException(500, f"Class mapping missing indices: {missing_idx}")

    top5: list[dict[str, Any]] = [
        {"class_name": ctx.idx_to_class[int(i)], "confidence": float(p)}
        for p, i in zip(top5_probs, top5_idx, strict=False)
    ]
    return PredictionResult(
        class_name=ctx.idx_to_class[int(top5_idx[0])],
        confidence=float(top5_probs[0]),
        top5=top5,
    )


def initialize_model(spec: ModelLoadSpec) -> tuple[nn.Module, dict[int, str], str | None]:
    """Load checkpoint if present, otherwise initialize random weights."""
    if spec.model_path.exists():
        model, classes, ckpt = load_model_from_checkpoint(
            spec.model_path,
            spec.cfg,
            spec.fallback_classes,
            spec.device,
        )
        return model, dict(enumerate(classes)), str(ckpt.get("val_acc", "?"))

    model = build_model(
        model_name=spec.cfg.model_name,
        num_classes=spec.cfg.num_classes,
        pretrained=False,
        dropout=spec.cfg.dropout,
    )
    return model.to(spec.device).eval(), dict(enumerate(spec.fallback_classes)), None
```

---

## `src/data/01_download.py`

Size: 25,070 bytes

```python
"""Download class images up to the target count using icrawler engines.

Usage:
    poetry run python -m src.data.01_download
"""

from __future__ import annotations

import time
from collections.abc import Callable
from pathlib import Path
from typing import Any

from icrawler.builtin import (
    BaiduImageCrawler,
    BingImageCrawler,
    FlickrImageCrawler,
    GoogleImageCrawler,
)

from src.utils import IMAGE_EXTENSIONS, PROJECT_ROOT, RAW_DIR, count_images

OUTPUT_DIR = RAW_DIR

TARGET_COUNT = 220
WAIT_SECONDS = 2.5

# Year ranges diversify Google search results
DATE_FILTERS = [
    ((2020, 1, 1), (2020, 12, 31)),
    ((2021, 1, 1), (2021, 12, 31)),
    ((2022, 1, 1), (2022, 12, 31)),
    ((2023, 1, 1), (2023, 12, 31)),
    ((2024, 1, 1), (2024, 12, 31)),
]

ENGINES = {
    "google": True,
    "bing": True,
    "baidu": True,
    # Flickr requires FLICKR_API_KEY env var
    "flickr": False,
}

# Leave empty to scan all classes
SELECTED: list[str] = []

# Multilingual query list per food class
FOODS = {
    # Soups
    "mercimek_corbasi": [
        "mercimek çorbası",
        "kırmızı mercimek",
        "türk mutfağı mercimek",
        "anadolu mercimek çorbası",
        "kış çorbası mercimek",
        "sıcak çorba mercimek",
        "refika mercimek çorbası",
        "nefis yemek mercimek",
        "mercimek çorbası porsiyon",
        "tek kişilik mercimek çorbası",
        "turkish red lentil",
        "lentil soup authentic",
        "best lentil soup",
        "easy lentil soup",
        "lentil soup winter",
        "lentil soup traditional",
        "Linsensuppe original",
        "soupe lentilles traditionnelle",
        "sopa lentejas casera",
        "zuppa lenticchie tradizionale",
    ],
    "domates_corbasi": [
        "domates çorbası",
        "kremalı domates çorbası",
        "türk mutfağı domates çorbası",
        "ege domates çorbası",
        "fesleğenli domates",
        "sarımsaklı domates çorbası",
        "refika domates çorbası",
        "nefis yemek domates",
        "domates çorbası porsiyon",
        "tek kişilik domates",
        "turkish tomato soup",
        "tomato soup authentic",
        "creamy tomato soup",
        "best tomato soup",
        "tomato soup winter",
        "Tomatensuppe original",
        "soupe tomates traditionnelle",
        "sopa tomate casera",
    ],
    "tavuk_suyu_corba": [
        "tavuk suyu çorba",
        "tavuk çorbası şehriyeli",
        "türk mutfağı tavuk çorbası",
        "anadolu tavuk çorbası",
        "limonlu tavuk çorbası",
        "sebzeli tavuk çorbası",
        "refika tavuk çorbası",
        "nefis yemek tavuk çorbası",
        "tavuk çorbası porsiyon",
        "tek kişilik tavuk çorbası",
        "turkish chicken soup",
        "chicken soup authentic",
        "best chicken soup",
        "easy chicken soup",
        "chicken noodle soup",
        "Hühnersuppe original",
        "soupe poulet traditionnelle",
        "sopa pollo casera",
    ],
    # Main dishes - meat & poultry
    "izgara_tavuk": [
        "ızgara tavuk",
        "tavuk göğsü ızgara",
        "tavuk but ızgara",
        "baharatlı tavuk ızgara",
        "limonlu tavuk ızgara",
        "türk usulü tavuk",
        "refika ızgara tavuk",
        "nefis yemek tavuk",
        "ızgara tavuk porsiyon",
        "tek kişilik ızgara tavuk",
        "grilled chicken",
        "grilled chicken authentic",
        "best grilled chicken",
        "easy grilled chicken",
        "grilled chicken dinner",
        "Grillhähnchen original",
        "poulet grillé traditionnel",
        "pollo parrilla casero",
    ],
    "kofte": [
        "köfte",
        "ızgara köfte",
        "türk köftesi",
        "baharatlı köfte",
        "soğanlı köfte",
        "maydanozlu köfte",
        "refika köfte",
        "nefis yemek köfte",
        "oktay usta köfte",
        "köfte porsiyon",
        "tek kişilik köfte",
        "turkish meatballs",
        "turkish kofte authentic",
        "best meatballs",
        "easy meatballs",
        "Frikadellen original",
        "boulettes traditionnelles",
        "albondigas caseras",
        "polpette tradizionali",
    ],
    "kuru_fasulye": [
        "kuru fasulye",
        "etli kuru fasulye",
        "türk usulü kuru fasulye",
        "güveçte kuru fasulye",
        "refika kuru fasulye",
        "nefis yemek kuru fasulye",
        "kuru fasulye porsiyon",
        "turkish white bean stew",
        "kuru fasulye authentic",
        "best white bean stew",
        "weiße Bohnen Eintopf",
        "haricots blancs sauce tomate",
    ],
    "etli_nohut": [
        "etli nohut",
        "kuzu etli nohut",
        "dana etli nohut",
        "salçalı nohut",
        "soğanlı nohut",
        "baharatlı nohut",
        "refika etli nohut",
        "nefis yemek nohut",
        "etli nohut porsiyon",
        "tek kişilik etli nohut",
        "chickpea stew meat",
        "chickpea stew authentic",
        "best chickpea stew",
        "easy chickpea stew",
        "Kichererbsen original",
        "ragoût pois chiches",
        "guiso garbanzos casero",
        "stufato ceci tradizionale",
    ],
    "karniyarik": [
        "karnıyarık",
        "fırında karnıyarık",
        "kıymalı karnıyarık",
        "domatesli karnıyarık",
        "biberli karnıyarık",
        "refika karnıyarık",
        "nefis yemek karnıyarık",
        "oktay usta karnıyarık",
        "karnıyarık porsiyon",
        "tek kişilik karnıyarık",
        "turkish stuffed eggplant",
        "karniyarik authentic",
        "best stuffed eggplant",
        "easy stuffed eggplant",
        "gefüllte Auberginen original",
        "aubergines farcies",
        "berenjenas rellenas caseras",
        "melanzane ripiene",
    ],
    "manti": [
        "mantı",
        "türk mantısı",
        "el açması mantı",
        "yoğurtlu mantı",
        "sarımsaklı mantı",
        "tereyağlı mantı",
        "refika mantı",
        "nefis yemek mantı",
        "oktay usta mantı",
        "mantı porsiyon",
        "tek kişilik mantı",
        "turkish manti",
        "turkish dumplings authentic",
        "best manti",
        "easy manti",
        "türkische Teigtaschen original",
        "raviolis turcs",
        "manti yogur casero",
        "manti yogurt tradizionale",
    ],
    # Main dishes - vegetables
    "zeytinyagli_fasulye": [
        "zeytinyağlı fasulye",
        "yeşil fasulye zeytinyağlı",
        "domatesli fasulye",
        "soğanlı fasulye",
        "sarımsaklı fasulye",
        "refika zeytinyağlı fasulye",
        "nefis yemek fasulye",
        "zeytinyağlı fasulye porsiyon",
        "tek kişilik fasulye",
        "turkish green beans",
        "green beans olive oil authentic",
        "best green beans",
        "easy green beans",
        "grüne Bohnen original",
        "haricots verts traditionnels",
        "judías verdes caseras",
        "fagiolini tradizionali",
    ],
    "yaprak_sarma": [
        "yaprak sarma",
        "zeytinyağlı yaprak sarma",
        "etli yaprak sarma",
        "asma yaprağı sarma",
        "refika yaprak sarma",
        "nefis yemek yaprak sarma",
        "yaprak sarma porsiyon",
        "turkish stuffed grape leaves",
        "dolma authentic",
        "best stuffed vine leaves",
        "gefüllte Weinblätter original",
        "feuilles de vigne farcies",
    ],
    "hamsi_tava": [
        "hamsi tava",
        "kızarmış hamsi",
        "mısır unlu hamsi tava",
        "karadeniz hamsi tava",
        "refika hamsi tava",
        "nefis yemek hamsi tava",
        "hamsi tava porsiyon",
        "turkish fried anchovies",
        "fried anchovies authentic",
        "best fried anchovies",
        "gebratene Sardellen",
        "anchois frits",
    ],
    "kisir": [
        "kısır",
        "türk kısırı",
        "maydanozlu kısır",
        "salçalı kısır",
        "limonlu kısır",
        "nar ekşili kısır",
        "refika kısır",
        "nefis yemek kısır",
        "oktay usta kısır",
        "kısır porsiyon",
        "tek kişilik kısır",
        "turkish kisir",
        "turkish bulgur salad authentic",
        "best kisir",
        "easy kisir",
        "Bulgursalat original",
        "salade boulgour",
        "ensalada bulgur casera",
        "insalata bulgur",
    ],
    "firin_sebze": [
        "fırında sebze",
        "fırında karışık sebze",
        "zeytinyağlı fırın sebze",
        "baharatlı fırın sebze",
        "refika fırın sebze",
        "nefis yemek fırın sebze",
        "fırında sebze porsiyon",
        "tek kişilik fırın sebze",
        "roasted vegetables",
        "oven roasted vegetables authentic",
        "best roasted vegetables",
        "easy roasted vegetables",
        "Ofengemüse original",
        "légumes rôtis",
        "verduras horno caseras",
        "verdure forno",
    ],
    # Pastries
    "pizza": [
        "pizza",
        "pizza margherita",
        "pepperoni pizza",
        "pizza dilimi",
        "bütün pizza",
        "pizza porsiyon",
        "ev yapımı pizza",
        "italyan pizza",
        "taş fırın pizza",
        "best pizza",
        "easy pizza",
        "homemade pizza",
        "authentic pizza",
        "italian pizza original",
        "Pizza original",
        "pizza traditionnelle",
        "pizza casera",
        "pizza tradizionale",
        "pizza napoletana",
    ],
    "lahmacun": [
        "lahmacun",
        "ev yapımı lahmacun",
        "taş fırın lahmacun",
        "çıtır lahmacun",
        "refika lahmacun",
        "nefis yemek lahmacun",
        "lahmacun porsiyon",
        "turkish lahmacun",
        "turkish flatbread meat",
        "lahmacun authentic",
        "türkische Pizza lahmacun",
        "lahmacun traditionnel",
    ],
    "borek": [
        "börek",
        "su böreği",
        "sigara böreği",
        "peynirli börek",
        "ıspanaklı börek",
        "kıymalı börek",
        "patatesli börek",
        "refika börek",
        "nefis yemek börek",
        "oktay usta börek",
        "börek porsiyon",
        "tek kişilik börek",
        "turkish borek",
        "turkish pastry authentic",
        "best turkish borek",
        "easy borek",
        "türkisches Gebäck original",
        "börek turc",
        "borek turco casero",
        "borek turca tradizionale",
    ],
    "simit": [
        "simit",
        "türk simidi",
        "susamlı simit",
        "sokak simidi",
        "çıtır simit",
        "refika simit",
        "nefis yemek simit",
        "simit porsiyon",
        "turkish simit",
        "turkish sesame bagel",
        "simit authentic",
        "türkischer Sesamring",
        "simit turc",
    ],
    "gozleme": [
        "gözleme",
        "peynirli gözleme",
        "ıspanaklı gözleme",
        "patatesli gözleme",
        "kıymalı gözleme",
        "yumurtalı gözleme",
        "refika gözleme",
        "nefis yemek gözleme",
        "oktay usta gözleme",
        "gözleme porsiyon",
        "tek kişilik gözleme",
        "turkish gozleme",
        "turkish flatbread authentic",
        "best turkish gozleme",
        "easy gozleme",
        "türkische Fladenbrot original",
        "gozleme turc",
        "gozleme turco casero",
        "gozleme turca",
    ],
    # Rice & sides
    "pirinc_pilavi": [
        "pirinç pilavı",
        "şehriyeli pilav",
        "tereyağlı pilav",
        "tavuklu pilav",
        "nohutlu pilav",
        "sebzeli pilav",
        "refika pilav",
        "nefis yemek pilav",
        "oktay usta pilav",
        "pilav porsiyon",
        "tek kişilik pilav",
        "turkish rice pilaf",
        "turkish rice authentic",
        "best turkish rice",
        "easy rice pilaf",
        "türkischer Reis original",
        "riz pilaf turc",
        "arroz pilaf casero",
        "riso pilaf",
    ],
    "bulgur_pilavi": [
        "bulgur pilavı",
        "domatesli bulgur pilavı",
        "salçalı bulgur pilavı",
        "soğanlı bulgur pilavı",
        "biberli bulgur pilavı",
        "sebzeli bulgur pilavı",
        "refika bulgur pilavı",
        "nefis yemek bulgur",
        "bulgur pilavı porsiyon",
        "tek kişilik bulgur pilavı",
        "turkish bulgur pilaf",
        "bulgur pilaf authentic",
        "best bulgur pilaf",
        "easy bulgur pilaf",
        "Bulgur Pilaw original",
        "pilaf boulgour",
        "pilaf bulgur casero",
        "pilaf bulgur",
    ],
    "patates_kizartmasi": [
        "patates kızartması",
        "çıtır patates kızartması",
        "baharatlı patates kızartması",
        "fırın patates",
        "elma dilim patates",
        "refika patates kızartması",
        "nefis yemek patates",
        "patates kızartması porsiyon",
        "tek kişilik patates kızartması",
        "french fries",
        "french fries authentic",
        "best french fries",
        "easy french fries",
        "crispy french fries",
        "homemade french fries",
        "Pommes frites original",
        "frites traditionnelles",
        "patatas fritas caseras",
        "patatine fritte tradizionali",
        "chips british",
    ],
    "midye": [
        "midye",
        "midye tava",
        "midye dolma",
        "soslu midye",
        "kızarmış midye",
        "sarımsaklı midye",
        "refika midye",
        "nefis yemek midye",
        "midye porsiyon",
        "tek kişilik midye",
        "mussels",
        "mussels authentic",
        "best mussels",
        "easy mussels",
        "fried mussels",
        "stuffed mussels",
        "garlic mussels",
        "Muscheln original",
        "moules traditionnelles",
        "mejillones caseros",
        "cozze tradizionali",
    ],
    # Breakfast
    "omlet": [
        "omlet",
        "peynirli omlet",
        "sebzeli omlet",
        "mantarlı omlet",
        "sucuklu omlet",
        "kaşarlı omlet",
        "refika omlet",
        "nefis yemek omlet",
        "omlet porsiyon",
        "tek kişilik omlet",
        "omelette",
        "cheese omelette authentic",
        "best omelette",
        "easy omelette",
        "french omelette original",
        "Omelett original",
        "omelette française",
        "tortilla francesa casera",
        "omelette italiana",
        "omelette breakfast",
    ],
    "pankek": [
        "pankek",
        "ballı pankek",
        "çilekli pankek",
        "çikolatalı pankek",
        "muzlu pankek",
        "yaban mersinli pankek",
        "refika pankek",
        "nefis yemek pankek",
        "pankek porsiyon",
        "tek kişilik pankek",
        "pancakes",
        "fluffy pancakes authentic",
        "best pancakes",
        "easy pancakes",
        "american pancakes original",
        "Pfannkuchen original",
        "pancakes françaises",
        "tortitas americanas caseras",
        "pancake americani",
        "pancake breakfast",
    ],
    "avokado_tost": [
        "avokado tost",
        "yumurtalı avokado tost",
        "domatesli avokado tost",
        "feta peynirli avokado tost",
        "avokado tost porsiyon",
        "tek kişilik avokado tost",
        "avocado toast",
        "avocado toast authentic",
        "best avocado toast",
        "easy avocado toast",
        "avocado toast breakfast",
        "avocado toast egg",
        "Avocado Toast original",
        "toast avocat",
        "tostada aguacate casera",
        "toast avocado",
        "homemade avocado toast",
        "healthy avocado toast",
    ],
    # Desserts
    "kek": [
        "kek",
        "çikolatalı kek",
        "vanilyalı kek",
        "meyveli kek",
        "havuçlu kek",
        "fındıklı kek",
        "refika kek",
        "nefis yemek kek",
        "oktay usta kek",
        "kek porsiyon",
        "tek kişilik kek",
        "kek dilimi",
        "cake",
        "chocolate cake authentic",
        "best cake",
        "easy cake",
        "homemade cake",
        "Kuchen original",
        "gâteau original",
        "pastel chocolate casero",
        "torta cioccolato",
        "birthday cake",
    ],
    "kurabiye": [
        "kurabiye",
        "un kurabiyesi",
        "cevizli kurabiye",
        "çikolatalı kurabiye",
        "fındıklı kurabiye",
        "bademli kurabiye",
        "refika kurabiye",
        "nefis yemek kurabiye",
        "oktay usta kurabiye",
        "kurabiye porsiyon",
        "tek kişilik kurabiye",
        "cookies",
        "turkish cookies authentic",
        "best cookies",
        "easy cookies",
        "homemade cookies",
        "Kekse original",
        "biscuits original",
        "galletas caseras",
        "biscotti fatti in casa",
        "turkish biscuits",
    ],
    "sutlac": [
        "sütlaç",
        "fırında sütlaç",
        "fındıklı sütlaç",
        "tarçınlı sütlaç",
        "kremalı sütlaç",
        "vanilyalı sütlaç",
        "refika sütlaç",
        "nefis yemek sütlaç",
        "oktay usta sütlaç",
        "sütlaç porsiyon",
        "tek kişilik sütlaç",
        "turkish rice pudding",
        "rice pudding authentic",
        "best rice pudding",
        "easy rice pudding",
        "homemade rice pudding",
        "Milchreis original",
        "riz au lait original",
        "arroz con leche casero",
        "riso al latte",
        "creamy rice pudding",
    ],
    "baklava": [
        "baklava",
        "fıstıklı baklava",
        "cevizli baklava",
        "gaziantep baklavası",
        "ev yapımı baklava",
        "refika baklava",
        "nefis yemek baklava",
        "baklava porsiyon",
        "turkish baklava",
        "pistachio baklava authentic",
        "best baklava",
        "türkisches Baklava",
        "baklava traditionnel",
    ],
}

def max_index(folder: Path) -> int:
    """Return highest numeric image stem in folder."""
    result = 0
    for p in folder.glob("*.*"):
        if p.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        try:
            result = max(result, int(p.stem))
        except ValueError:
            continue
    return result


def pick_date_filter(offset: int):
    """Cycle through DATE_FILTERS by offset."""
    if not DATE_FILTERS:
        return None
    return DATE_FILTERS[offset % len(DATE_FILTERS)]


# -------------------------------------------------------------------
# PER-ENGINE DOWNLOAD FUNCTIONS
# -------------------------------------------------------------------
def download_google(folder: Path, query: str, count: int, offset: int, date_filter=None):
    try:
        crawler = GoogleImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        kwargs = {
            "keyword": query,
            "max_num": count,
            "min_size": (200, 200),
            "file_idx_offset": offset,
        }
        if date_filter:
            kwargs["filters"] = {"date": date_filter}
        crawler.crawl(**kwargs)
    except Exception as e:
        print(f"    Google ERROR: {e}")


def download_bing(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = BingImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Bing ERROR: {e}")


def download_baidu(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = BaiduImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Baidu ERROR: {e}")


def download_flickr(folder: Path, query: str, count: int, offset: int):
    try:
        crawler = FlickrImageCrawler(
            feeder_threads=1,
            parser_threads=1,
            downloader_threads=2,
            storage={"root_dir": str(folder)},
        )
        crawler.crawl(keyword=query, max_num=count, min_size=(200, 200), file_idx_offset=offset)
    except Exception as e:
        print(f"    Flickr ERROR: {e}")


ENGINE_FUNCTIONS: dict[str, Callable[..., None]] = {
    "google": download_google,
    "bing": download_bing,
    "baidu": download_baidu,
    "flickr": download_flickr,
}


# -------------------------------------------------------------------
# DOWNLOAD UNTIL TARGET
# -------------------------------------------------------------------
def download_until_target(folder: Path, queries: list, target: int, offset: int):
    """Crawl active engines until folder reaches target count."""
    if target <= 0:
        return

    active_engines = [name for name, on in ENGINES.items() if on]

    if not active_engines:
        print("    ERROR: No active engines!")
        return

    total_combos = len(active_engines) * len(queries)
    share = max(target // total_combos, 10)

    print(
        f"    {len(active_engines)} engines x {len(queries)} queries = "
        f"{total_combos} combos, ~{share} each"
    )

    idx = 0
    for query in queries:
        current = count_images(folder)
        if current >= target:
            print(f"    Target reached ({current}/{target}), stopping")
            return

        remaining = target - current
        turn_share = min(share, remaining)

        for engine_name in active_engines:
            current = count_images(folder)
            if current >= target:
                print(f"    Target reached ({current}/{target}), stopping")
                return

            remaining = target - current
            engine_share = min(turn_share, remaining)

            engine_fn = ENGINE_FUNCTIONS[engine_name]

            # Rotate date filter per Google query
            if engine_name == "google":
                date_filter = pick_date_filter(idx)
                engine_fn(folder, query, engine_share, offset + idx * 100000, date_filter)
            else:
                engine_fn(folder, query, engine_share, offset + idx * 100000)

            idx += 1
            time.sleep(WAIT_SECONDS)

        after = count_images(folder)
        if after >= target:
            print(f"    Target reached: {after}/{target}")
            return

    final = count_images(folder)
    print(f"    Loop finished, current: {final}/{target}")


# -------------------------------------------------------------------
# MAIN
# -------------------------------------------------------------------
def main():
    print(f"Project root : {PROJECT_ROOT}")
    print(f"Output dir   : {OUTPUT_DIR}")
    print(f"Output exists: {OUTPUT_DIR.exists()}")
    print(f"Active engines: {[k for k, v in ENGINES.items() if v]}")
    print(f"Selected classes: {len(SELECTED) if SELECTED else f'ALL ({len(FOODS)})'}")
    print(f"Target/class : {TARGET_COUNT}")
    print()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    target_list = SELECTED if SELECTED else list(FOODS.keys())

    print(f"{'Class':<25} {'Current':>8} {'Target':>8} {'Status':>10}")
    print("-" * 60)

    plan: list[str] = []

    for class_name in target_list:
        if class_name not in FOODS:
            print(f"[WARN] {class_name}: not in FOODS, skipping")
            continue

        folder = OUTPUT_DIR / class_name
        folder.mkdir(parents=True, exist_ok=True)

        current = count_images(folder)
        missing = TARGET_COUNT - current

        if missing <= 0:
            print(f"{class_name:<25} {current:>8} {TARGET_COUNT:>8} {'DONE':>10}")
            continue

        print(f"{class_name:<25} {current:>8} {TARGET_COUNT:>8} {'MISSING':>10}")
        plan.append(class_name)

    print("-" * 60)
    print(f"Classes to download: {len(plan)}")

    if not plan:
        print("All classes at target.")
        return

    answer = input("\nStart downloading? (y/n): ").strip().lower()
    if answer != "y":
        print("Cancelled.")
        return

    for class_name in plan:
        folder = OUTPUT_DIR / class_name
        before = count_images(folder)
        offset = max_index(folder) + 1

        print(f"\n[{class_name}] start={before}, target={TARGET_COUNT}, offset={offset}")

        download_until_target(folder, FOODS[class_name], TARGET_COUNT, offset)

        after = count_images(folder)
        print(f"  RESULT: {before} -> {after} (+{after - before})")

    print("\nDownload finished.")
    print("Next step: poetry run python -m src.data.02_filter_broken")


if __name__ == "__main__":
    main()
```

---

## `src/data/02_filter_broken.py`

Size: 5,763 bytes

```python
"""Detect and permanently delete corrupted or undersized (<200x200) images.

Usage:
    poetry run python -m src.data.02_filter_broken --dry-run
    poetry run python -m src.data.02_filter_broken
    poetry run python -m src.data.02_filter_broken --quick
"""

from __future__ import annotations

import argparse
import csv
import warnings
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime
from pathlib import Path
from typing import Any

from PIL import Image
from tqdm import tqdm

from src.utils import RAW_DIR, REPORT_DIR, list_class_dirs, list_images

warnings.filterwarnings("ignore", category=UserWarning, module="PIL")
warnings.filterwarnings("ignore", category=UserWarning, module="PIL.TiffImagePlugin")

MIN_SIZE = 200
DEFAULT_WORKERS = 4
_EXIF_ORIENTATION_TAG = 0x0112
_EXIF_SWAP_ORIENTATIONS = {5, 6, 7, 8}


def check_single_image(task: tuple[str, bool]) -> tuple[str, str, int, int, str]:
    """Validate image readability, EXIF dimensions, and pixel integrity."""
    warnings.filterwarnings("ignore", category=UserWarning)
    path_str, quick = task
    path = Path(path_str)

    if not path.exists():
        return ("missing", path_str, 0, 0, "file not found")

    try:
        with Image.open(path) as img:
            w, h = img.size
            try:
                # Inspect EXIF tag only to avoid full pixel decode
                if img.getexif().get(_EXIF_ORIENTATION_TAG) in _EXIF_SWAP_ORIENTATIONS:
                    w, h = h, w
            except Exception:
                pass

            if w < MIN_SIZE or h < MIN_SIZE:
                return ("small", path_str, w, h, f"{w}x{h}")

            if not quick:
                try:
                    img.load()
                except Exception as e:
                    return ("broken", path_str, w, h, f"load: {type(e).__name__}")

            return ("ok", path_str, w, h, "")

    except FileNotFoundError:
        return ("missing", path_str, 0, 0, "file not found")
    except Image.UnidentifiedImageError:
        return ("broken", path_str, 0, 0, "unidentified format")
    except OSError as e:
        return ("broken", path_str, 0, 0, f"OSError: {e}")
    except Exception as e:
        return ("broken", path_str, 0, 0, f"{type(e).__name__}: {e}")


def process_class(
    class_dir: Path,
    dry_run: bool,
    quick: bool,
    executor: ProcessPoolExecutor,
    csv_writer: Any = None,
) -> dict[str, int]:
    """Check all images in a class directory and delete invalid ones."""
    class_name = class_dir.name
    images = list_images(class_dir)
    stats = {"total": len(images), "ok": 0, "small": 0, "broken": 0, "missing": 0}

    if not images:
        return stats

    tasks = [(str(p), quick) for p in images]
    results = list(
        tqdm(
            executor.map(check_single_image, tasks),
            total=len(images),
            desc=f"[{class_name}]",
            leave=False,
            ncols=80,
        )
    )

    for status, path_str, w, h, reason in results:
        stats[status] += 1
        if csv_writer:
            csv_writer.writerow([class_name, Path(path_str).name, status, w, h, reason])
        if status != "ok" and not dry_run:
            try:
                Path(path_str).unlink(missing_ok=True)
            except OSError as e:
                print(f"  DELETE ERROR: {path_str}: {e}")

    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Delete broken or undersized images.")
    parser.add_argument("--dry-run", action="store_true", help="Report only without deleting files")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS, help="Worker processes")
    parser.add_argument("--csv", type=str, default="", help="Custom CSV report path")
    parser.add_argument("--quick", action="store_true", help="Header check only (skip pixel load)")
    args = parser.parse_args()

    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        return

    csv_file = None
    csv_writer = None
    csv_path: Path | None = None
    if not args.dry_run:
        if args.csv:
            csv_path = Path(args.csv)
        else:
            REPORT_DIR.mkdir(parents=True, exist_ok=True)
            ts = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_path = REPORT_DIR / f"filter_broken_{ts}.csv"
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        csv_file = csv_path.open("w", newline="", encoding="utf-8")
        csv_writer = csv.writer(csv_file)
        csv_writer.writerow(["class", "filename", "status", "width", "height", "reason"])

    classes = list_class_dirs(RAW_DIR)
    print(f"Classes: {len(classes)}")
    print(f"Mode   : {'DRY RUN' if args.dry_run else 'DELETE'} | Quick: {args.quick}\n")

    grand_total = {"total": 0, "ok": 0, "small": 0, "broken": 0, "missing": 0}
    try:
        with ProcessPoolExecutor(max_workers=args.workers) as executor:
            for class_dir in classes:
                s = process_class(class_dir, args.dry_run, args.quick, executor, csv_writer)
                for k in grand_total:
                    grand_total[k] += s[k]
                print(
                    f"  {class_dir.name:<25} total={s['total']:>4} ok={s['ok']:>4} "
                    f"small={s['small']:>3} broken={s['broken']:>3} missing={s['missing']:>2}"
                )
    finally:
        if csv_file is not None:
            csv_file.close()

    flagged = grand_total["small"] + grand_total["broken"] + grand_total["missing"]
    print("\n" + "=" * 60)
    print(f"Total: {grand_total['total']} | OK: {grand_total['ok']} | Flagged: {flagged}")

    if csv_path is not None:
        print(f"CSV report: {csv_path}")


if __name__ == "__main__":
    main()
```

---

## `src/data/03_deduplicate.py`

Size: 2,394 bytes

```python
"""Remove exact pixel-level duplicate images inside each raw class using MD5 hashes.

Usage:
    poetry run python -m src.data.03_deduplicate
    poetry run python -m src.data.03_deduplicate --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import warnings
from pathlib import Path

from PIL import Image

from src.utils import RAW_DIR, list_class_dirs, list_images

warnings.filterwarnings("ignore", category=UserWarning, module="PIL")


def clean_class(folder: Path, dry_run: bool) -> dict[str, int]:
    """Scan a class folder and remove duplicate images."""
    images = list_images(folder)
    stats = {"before": len(images), "after": 0, "dup": 0, "errors": 0}
    seen: set[str] = set()
    kept = 0

    for img_path in images:
        try:
            with Image.open(img_path) as img:
                rgb_img = img if img.mode == "RGB" else img.convert("RGB")
                digest = hashlib.md5(rgb_img.tobytes()).hexdigest()

            if digest in seen:
                if not dry_run:
                    img_path.unlink()
                stats["dup"] += 1
            else:
                seen.add(digest)
                kept += 1
        except Exception:
            stats["errors"] += 1

    stats["after"] = kept
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Remove duplicate images per class.")
    parser.add_argument("--dry-run", action="store_true", help="Report duplicates without deleting")
    args = parser.parse_args()

    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        return

    classes = list_class_dirs(RAW_DIR)
    print(f"Mode: {'DRY RUN' if args.dry_run else 'DELETE'} | Classes: {len(classes)}\n")
    print(f"{'Class':<25} {'Before':>6} {'After':>6} {'Dup':>5} {'Err':>5}")
    print("-" * 55)

    totals = {"before": 0, "after": 0, "dup": 0, "errors": 0}
    for class_dir in classes:
        s = clean_class(class_dir, dry_run=args.dry_run)
        for k in totals:
            totals[k] += s[k]
        print(
            f"{class_dir.name:<25} {s['before']:>6} {s['after']:>6} "
            f"{s['dup']:>5} {s['errors']:>5}"
        )

    print("-" * 55)
    print(
        f"{'TOTAL':<25} {totals['before']:>6} {totals['after']:>6} "
        f"{totals['dup']:>5} {totals['errors']:>5}"
    )


if __name__ == "__main__":
    main()
```

---

## `src/data/04_trim.py`

Size: 2,390 bytes

```python
"""Move excess images beyond target per class from data/raw/ to data/extradata/.

Usage:
    poetry run python -m src.data.04_trim
    poetry run python -m src.data.04_trim --target 200 --dry-run
"""

from __future__ import annotations

import argparse
import random
from pathlib import Path

from src.utils import DEFAULT_SEED, EXTRA_DIR, RAW_DIR, list_class_dirs, list_images, safe_move

DEFAULT_TARGET = 200


def trim_class(class_dir: Path, target_count: int, dry_run: bool) -> dict[str, int]:
    """Keep target_count images in class_dir and move excess to extradata/."""
    images = list_images(class_dir)
    stats = {"before": len(images), "after": len(images), "moved": 0}
    if len(images) <= target_count:
        return stats

    rng = random.Random(DEFAULT_SEED)
    rng.shuffle(images)

    excess = images[target_count:]
    if dry_run:
        stats["moved"] = len(excess)
        stats["after"] = target_count
        return stats

    target_dir = EXTRA_DIR / class_dir.name
    moved = 0
    for img_path in excess:
        if safe_move(img_path, target_dir) is not None:
            moved += 1

    stats["moved"] = moved
    stats["after"] = len(images) - moved
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Trim excess class images to extradata/.")
    parser.add_argument("--target", type=int, default=DEFAULT_TARGET, help="Max images per class")
    parser.add_argument("--dry-run", action="store_true", help="Report only without moving")
    args = parser.parse_args()

    if args.target < 0:
        raise ValueError(f"--target must be >= 0, got {args.target}")

    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        return

    classes = list_class_dirs(RAW_DIR)
    print(f"Target: {args.target}/class | Mode: {'DRY RUN' if args.dry_run else 'MOVE'}\n")
    print(f"{'Class':<25} {'Before':>6} {'After':>6} {'Moved':>8}")
    print("-" * 55)

    totals = {"before": 0, "after": 0, "moved": 0}
    for class_dir in classes:
        s = trim_class(class_dir, args.target, args.dry_run)
        for k in totals:
            totals[k] += s[k]
        print(f"{class_dir.name:<25} {s['before']:>6} {s['after']:>6} {s['moved']:>8}")

    print("-" * 55)
    print(f"{'TOTAL':<25} {totals['before']:>6} {totals['after']:>6} {totals['moved']:>8}")


if __name__ == "__main__":
    main()
```

---

## `src/data/06_split.py`

Size: 2,708 bytes

```python
"""Split data/raw/ classes into data/processed/{train,val,test}/ (25/25/50).

Usage:
    poetry run python -m src.data.06_split
"""

from __future__ import annotations

import argparse
import random
import shutil
from pathlib import Path

from src.utils import DEFAULT_SEED, PROCESSED_DIR, RAW_DIR, list_class_dirs, list_images, safe_copy

TRAIN_RATIO = 0.25
VAL_RATIO = 0.25
TEST_RATIO = 0.50


def split_class(class_dir: Path) -> dict[str, int]:
    """Deterministically copy class images into train, val, and test splits."""
    images = list_images(class_dir)
    rng = random.Random(DEFAULT_SEED)
    rng.shuffle(images)

    n = len(images)
    n_train = int(n * TRAIN_RATIO)
    n_val = int(n * VAL_RATIO)

    splits = {
        "train": images[:n_train],
        "val": images[n_train : n_train + n_val],
        "test": images[n_train + n_val :],
    }

    copied_counts: dict[str, int] = {}
    for split_name, split_imgs in splits.items():
        dst_dir = PROCESSED_DIR / split_name / class_dir.name
        copied = 0
        for img in split_imgs:
            if safe_copy(img, dst_dir) is None:
                raise RuntimeError(f"Failed to copy {img} to {dst_dir}")
            copied += 1
        copied_counts[split_name] = copied

    return {
        "total": n,
        "train": copied_counts["train"],
        "val": copied_counts["val"],
        "test": copied_counts["test"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Stratified 25/25/50 split into data/processed/.")
    parser.add_argument("--no-clean", action="store_true", help="Do not delete existing processed/")
    args = parser.parse_args()

    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        return

    if not args.no_clean and PROCESSED_DIR.exists():
        print(f"Cleaning existing directory: {PROCESSED_DIR}")
        shutil.rmtree(PROCESSED_DIR)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    classes = list_class_dirs(RAW_DIR)
    print(f"Ratios: train={TRAIN_RATIO}, val={VAL_RATIO}, test={TEST_RATIO} | Classes: {len(classes)}\n")
    print(f"{'Class':<25} {'Total':>7} {'Train':>7} {'Val':>6} {'Test':>6}")
    print("-" * 60)

    totals = {"total": 0, "train": 0, "val": 0, "test": 0}
    for class_dir in classes:
        s = split_class(class_dir)
        for k in totals:
            totals[k] += s[k]
        print(
            f"{class_dir.name:<25} {s['total']:>7} {s['train']:>7} {s['val']:>6} {s['test']:>6}"
        )

    print("-" * 60)
    print(
        f"{'TOTAL':<25} {totals['total']:>7} {totals['train']:>7} "
        f"{totals['val']:>6} {totals['test']:>6}"
    )


if __name__ == "__main__":
    main()
```

---

## `src/data/07_renumber.py`

Size: 3,860 bytes

```python
"""Sequentially renumber class images as 000001, 000002, ...

Usage:
    poetry run python -m src.data.07_renumber
    poetry run python -m src.data.07_renumber --raw-only
    poetry run python -m src.data.07_renumber --processed-only --splits train,val
    poetry run python -m src.data.07_renumber --dry-run
"""

from __future__ import annotations

import argparse
import uuid
from pathlib import Path

from src.utils import PROCESSED_DIR, RAW_DIR, SPLITS, count_images, list_class_dirs, list_images


def renumber_class(
    class_dir: Path,
    dry_run: bool = False,
    prefix: str = "",
    pad: int = 6,
) -> int:
    """Rename all images in class_dir to sequential 1..N zero-padded filenames."""
    if not class_dir.exists() or not class_dir.is_dir():
        return 0

    images = list_images(class_dir)
    if not images:
        return 0

    expected_names = [f"{prefix}{i:0{pad}d}{img.suffix.lower()}" for i, img in enumerate(images, 1)]
    actual_names = [img.name for img in images]
    if actual_names == expected_names:
        return 0

    run_token = uuid.uuid4().hex[:8]
    staged: list[tuple[Path, Path]] = []
    for i, img in enumerate(images, 1):
        temp_path = class_dir / f"_tmp_{run_token}_{i:0{pad}d}{img.suffix.lower()}"
        if temp_path.exists():
            raise FileExistsError(f"Temp target already exists: {temp_path}")
        if not dry_run:
            img.rename(temp_path)
        staged.append((temp_path, img))

    renamed = 0
    for i, (temp, _) in enumerate(staged, 1):
        final_path = class_dir / f"{prefix}{i:0{pad}d}{temp.suffix.lower()}"
        if not dry_run:
            if final_path.exists():
                raise FileExistsError(f"Target already exists: {final_path}")
            temp.rename(final_path)
        renamed += 1

    return renamed


def renumber_dir(base_dir: Path, dry_run: bool) -> int:
    """Renumber every class directory inside base_dir."""
    if not base_dir.exists():
        print(f"  ({base_dir.name}/ missing, skipped)")
        return 0

    classes = list_class_dirs(base_dir)
    if not classes:
        print("  (empty)")
        return 0

    print(f"{'Class':<25} {'Count':>6} {'Renamed':>8}")
    print("-" * 42)
    total = 0
    for class_dir in classes:
        before = count_images(class_dir)
        renamed = renumber_class(class_dir, dry_run=dry_run)
        total += renamed
        print(f"  {class_dir.name:<23} {before:>6} {renamed:>8}")
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Renumber raw and/or processed images.")
    grp = parser.add_mutually_exclusive_group()
    grp.add_argument("--raw-only", action="store_true", help="Only process data/raw/")
    grp.add_argument("--processed-only", action="store_true", help="Only process data/processed/")
    parser.add_argument("--splits", type=str, default="train,val,test", help="Processed splits")
    parser.add_argument("--dry-run", action="store_true", help="Preview without renaming")
    args = parser.parse_args()

    do_raw = not args.processed_only
    do_processed = not args.raw_only
    print(f"Mode: {'DRY RUN' if args.dry_run else 'RENAME'} | Raw={do_raw} | Processed={do_processed}\n")

    total = 0
    if do_raw:
        print("=== RAW (data/raw/) ===")
        total += renumber_dir(RAW_DIR, args.dry_run)
        print()

    if do_processed:
        splits = [s.strip() for s in args.splits.split(",") if s.strip()]
        invalid = [s for s in splits if s not in SPLITS]
        if invalid:
            print(f"ERROR: invalid splits: {invalid}")
            return

        for split in splits:
            print(f"=== PROCESSED ({split}) ===")
            total += renumber_dir(PROCESSED_DIR / split, args.dry_run)
            print()

    print(f"TOTAL renamed: {total}")


if __name__ == "__main__":
    main()
```

---

## `src/data/10_status.py`

Size: 3,813 bytes

```python
"""Report image counts and disk usage across all data/ subdirectories.

Usage:
    poetry run python -m src.data.10_status
"""

from __future__ import annotations

from src.utils import (
    DATA_DIR,
    EXTRA_DIR,
    PROCESSED_DIR,
    PROJECT_ROOT,
    RAW_DIR,
    SPLITS,
    count_images,
    folder_size_bytes,
    human_mb,
    list_class_dirs,
)


def report_raw() -> tuple[int, int]:
    """Report per-class image counts and sizes in data/raw/."""
    print("=" * 70)
    print("RAW STATUS (data/raw/)")
    print("=" * 70)
    if not RAW_DIR.exists():
        print(f"  {RAW_DIR} missing!")
        return 0, 0

    classes = list_class_dirs(RAW_DIR)
    if not classes:
        print("  (empty)")
        return 0, 0

    print(f"{'Class':<25} {'Images':>8} {'Size':>12}")
    print("-" * 50)

    total_count = total_size = 0
    for c in classes:
        n = count_images(c)
        s = folder_size_bytes(c)
        total_count += n
        total_size += s
        flag = "  <-- LOW" if n < 200 else ""
        print(f"{c.name:<25} {n:>8} {human_mb(s):>12}{flag}")

    print("-" * 50)
    print(f"{'TOTAL':<25} {total_count:>8} {human_mb(total_size):>12}\n")
    return total_count, total_size


def report_split() -> tuple[int, int]:
    """Report train/val/test split counts and sizes in data/processed/."""
    print("=" * 70)
    print("SPLIT STATUS (data/processed/)")
    print("=" * 70)
    if not PROCESSED_DIR.exists():
        print(f"  {PROCESSED_DIR} missing!\n")
        return 0, 0

    print(f"{'Split':<10} {'Classes':>7} {'Images':>8} {'Size':>12}")
    print("-" * 40)

    total_count = total_size = 0
    for split in SPLITS:
        split_dir = PROCESSED_DIR / split
        if not split_dir.exists():
            print(f"{split:<10} {'-':>7} {'0':>8} {'-':>12}")
            continue
        classes = list_class_dirs(split_dir)
        n = sum(count_images(c) for c in classes)
        s = folder_size_bytes(split_dir)
        total_count += n
        total_size += s
        print(f"{split:<10} {len(classes):>7} {n:>8} {human_mb(s):>12}")

    print("-" * 40)
    print(f"{'TOTAL':<10} {'':>7} {total_count:>8} {human_mb(total_size):>12}\n")
    return total_count, total_size


def report_other() -> dict[str, tuple[int, int]]:
    """Report extradata folder statistics."""
    print("=" * 70)
    print("OTHER DIRECTORIES")
    print("=" * 70)

    folders = {
        "extradata": EXTRA_DIR,
    }
    results: dict[str, tuple[int, int]] = {}
    for name, path in folders.items():
        if not path.exists():
            print(f"{name:<25} {'MISSING':>8} {'-':>12}")
            results[name] = (0, 0)
            continue
        classes = list_class_dirs(path)
        n = sum(count_images(c) for c in classes)
        s = folder_size_bytes(path)
        results[name] = (n, s)
        print(f"{name:<25} {n:>8} {human_mb(s):>12}  ({len(classes)} classes)")

    print()
    return results


def main() -> None:
    print(f"\nProject root : {PROJECT_ROOT}")
    print(f"Data dir     : {DATA_DIR}\n")

    raw_n, raw_s = report_raw()
    proc_n, proc_s = report_split()
    other = report_other()

    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print(f"{'Directory':<28} {'Images':>10} {'Size':>14}")
    print("-" * 55)
    print(f"{'raw':<28} {raw_n:>10} {human_mb(raw_s):>14}")
    print(f"{'processed (train+val+test)':<28} {proc_n:>10} {human_mb(proc_s):>14}")
    for name, (cnt, sz) in other.items():
        print(f"{name:<28} {cnt:>10} {human_mb(sz):>14}")
    print("-" * 55)

    grand_count = raw_n + proc_n + sum(v[0] for v in other.values())
    grand_size = raw_s + proc_s + sum(v[1] for v in other.values())
    print(f"{'TOTAL (disk)':<28} {grand_count:>10} {human_mb(grand_size):>14}\n")


if __name__ == "__main__":
    main()
```

---

## `src/data/11_manage.py`

Size: 6,292 bytes

```python
"""Maintenance CLI for restoring extradata images or clearing staging folders.

Usage:
    poetry run python -m src.data.11_manage restore extra
    poetry run python -m src.data.11_manage restore extra --dry-run
    poetry run python -m src.data.11_manage clear broken --hard
    poetry run python -m src.data.11_manage clear processed
    poetry run python -m src.data.11_manage clear processed --merge --move
"""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from src.utils import (
    BROKEN_DIR,
    EXTRA_DIR,
    PROCESSED_DIR,
    RAW_DIR,
    SPLITS,
    count_images,
    folder_size_bytes,
    human_mb,
    list_class_dirs,
    list_images,
    safe_copy,
    safe_move,
)

RESTORE_TARGETS = {
    "extra": EXTRA_DIR,
}


def restore_to_raw(source_dir: Path, dry_run: bool) -> None:
    """Move all class images from source_dir back into data/raw/ safely."""
    print(f"Source: {source_dir}")
    print(f"Target: {RAW_DIR}")
    print(f"Mode  : {'DRY RUN' if dry_run else 'MOVE'}\n")

    if not source_dir.exists():
        print(f"{source_dir.name}/ does not exist.")
        return

    class_dirs = list_class_dirs(source_dir)
    if not class_dirs:
        print(f"{source_dir.name}/ is empty.")
        return

    print(f"{'Class':<25} {'Files':>10}")
    print("-" * 38)

    total = 0
    for class_dir in class_dirs:
        files = [p for p in sorted(class_dir.iterdir()) if p.is_file()]
        moved = 0
        if dry_run:
            moved = len(files)
        else:
            target_dir = RAW_DIR / class_dir.name
            for img_path in files:
                if safe_move(img_path, target_dir) is not None:
                    moved += 1
            try:
                class_dir.rmdir()
            except OSError:
                pass
        total += moved
        print(f"{class_dir.name:<25} {moved:>10}")

    print("-" * 38)
    print(f"{'TOTAL':<25} {total:>10}\n")

    if not dry_run:
        try:
            source_dir.rmdir()
            print(f"{source_dir.name}/ removed.")
        except OSError:
            print(f"{source_dir.name}/ is not empty yet.")


def clear_broken(hard: bool, yes: bool, dry_run: bool) -> None:
    """Delete contents of data/brokendata/ (soft) or the folder itself (hard)."""
    if not BROKEN_DIR.exists():
        print("brokendata/ does not exist.")
        return

    classes = list_class_dirs(BROKEN_DIR)
    total_count = sum(count_images(c) for c in classes)
    total_size = folder_size_bytes(BROKEN_DIR)

    print(f"Target : {BROKEN_DIR}")
    print(f"Classes: {len(classes)} | Images: {total_count} | Size: {human_mb(total_size)}")
    print(f"Mode   : {'HARD' if hard else 'SOFT'}{' (DRY RUN)' if dry_run else ''}\n")

    if dry_run:
        return
    if total_count == 0 and not hard:
        print("Nothing to delete.")
        return

    if not yes and input("Continue? (y/n): ").strip().lower() != "y":
        print("Cancelled.")
        return

    if hard:
        shutil.rmtree(BROKEN_DIR)
        print(f"Removed: {BROKEN_DIR}")
        return

    for p in BROKEN_DIR.iterdir():
        if p.is_file():
            p.unlink()
        elif p.is_dir():
            shutil.rmtree(p)
    print(f"Cleared contents: {BROKEN_DIR}")


def clear_processed(yes: bool, dry_run: bool, merge: bool, move: bool) -> None:
    """Delete data/processed/ or merge splits back into data/raw/."""
    if not PROCESSED_DIR.exists():
        print("processed/ does not exist.")
        return

    if merge:
        print(f"Merge mode: {'MOVE' if move else 'COPY'} processed -> raw")
        counts = {"files": 0, "done": 0}
        for split in SPLITS:
            split_dir = PROCESSED_DIR / split
            if not split_dir.exists():
                continue
            for class_dir in list_class_dirs(split_dir):
                for img_path in list_images(class_dir):
                    counts["files"] += 1
                    if dry_run:
                        continue
                    op = safe_move if move else safe_copy
                    if op(img_path, RAW_DIR / class_dir.name) is not None:
                        counts["done"] += 1
        print(f"Found: {counts['files']} | Processed: {counts['done']}")
        return

    total_size = folder_size_bytes(PROCESSED_DIR)
    print(f"Target: {PROCESSED_DIR} ({human_mb(total_size)})")
    for split in SPLITS:
        sd = PROCESSED_DIR / split
        if sd.exists():
            n = sum(count_images(c) for c in list_class_dirs(sd))
            print(f"  {split:<6}: {n:>5} images")

    if dry_run:
        print("\nDRY RUN - nothing deleted.")
        return
    if not yes and input(f"\nDelete {PROCESSED_DIR}? (yes): ").strip() != "yes":
        print("Cancelled.")
        return

    shutil.rmtree(PROCESSED_DIR)
    print(f"Removed: {PROCESSED_DIR}")


def main() -> None:
    parser = argparse.ArgumentParser(description="ChefAI data management and recovery tool.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_restore = sub.add_parser("restore", help="Move images back to data/raw/")
    p_restore.add_argument("target", choices=sorted(RESTORE_TARGETS.keys()))
    p_restore.add_argument("--dry-run", action="store_true")

    p_clear = sub.add_parser("clear", help="Clear staging directories")
    p_clear.add_argument("target", choices=["broken", "processed"])
    p_clear.add_argument("--hard", action="store_true", help="Remove brokendata/ folder itself")
    p_clear.add_argument("--merge", action="store_true", help="Merge processed/ back into raw/")
    p_clear.add_argument("--move", action="store_true", help="Move instead of copy during --merge")
    p_clear.add_argument("--yes", action="store_true", help="Skip confirmation prompt")
    p_clear.add_argument("--dry-run", action="store_true")

    args = parser.parse_args()

    if args.command == "restore":
        restore_to_raw(RESTORE_TARGETS[args.target], dry_run=args.dry_run)
    elif args.command == "clear":
        if args.target == "broken":
            clear_broken(hard=args.hard, yes=args.yes, dry_run=args.dry_run)
        else:
            clear_processed(yes=args.yes, dry_run=args.dry_run, merge=args.merge, move=args.move)


if __name__ == "__main__":
    main()
```

---

## `src/data/__init__.py`

Size: 0 bytes

_(empty file)_

```python

```

---

## `src/models/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `src/models/20_train.py`

Size: 4,364 bytes

```python
"""ChefAI model training CLI entrypoint.

Usage:
    poetry run python -m src.models.20_train --epochs 50 --batch-size 8
"""

from __future__ import annotations

import argparse
import warnings
from collections.abc import Sequence

import torch

from src.models.config import CLASS_TO_IDX, CLASSES, ModelConfig, TrainConfig
from src.models.dataset import create_split_loader
from src.models.engine import set_seed
from src.models.model import get_device
from src.models.trainer import (
    ExperimentTracker,
    MlflowTracker,
    NullTracker,
    TrainingContext,
    TrainOptions,
    run_training,
)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse training CLI arguments."""
    parser = argparse.ArgumentParser(description="Train ChefAI classification model.")
    parser.add_argument("--epochs", type=int, default=None)
    parser.add_argument("--batch-size", type=int, default=None)
    parser.add_argument("--lr", type=float, default=None)
    parser.add_argument("--no-mlflow", action="store_true")
    parser.add_argument("--no-mixup", action="store_true", help="Disable MixUp and CutMix")
    parser.add_argument("--no-ema", action="store_true", help="Disable EMA model tracking")
    parser.add_argument(
        "--freeze-epochs",
        type=int,
        default=3,
        help="Freeze backbone for initial N epochs (0 disables)",
    )
    return parser.parse_args(argv)


def apply_cli_overrides(cfg: TrainConfig, args: argparse.Namespace) -> TrainOptions:
    """Apply CLI overrides onto TrainConfig and return TrainOptions."""
    if args.epochs is not None:
        if args.epochs < 1:
            raise ValueError(f"--epochs must be >= 1, got {args.epochs}")
        cfg.epochs = args.epochs
    if args.batch_size is not None:
        if args.batch_size < 1:
            raise ValueError(f"--batch-size must be >= 1, got {args.batch_size}")
        cfg.batch_size = args.batch_size
    if args.lr is not None:
        if args.lr <= 0:
            raise ValueError(f"--lr must be > 0, got {args.lr}")
        cfg.learning_rate = args.lr
    if args.freeze_epochs < 0:
        raise ValueError(f"--freeze-epochs must be >= 0, got {args.freeze_epochs}")
    return TrainOptions(
        use_mixup=not args.no_mixup,
        use_ema=not args.no_ema,
        freeze_epochs=int(args.freeze_epochs),
    )


def main() -> None:
    """Configure environment, loaders, tracker, and run training."""
    warnings.filterwarnings(
        "ignore",
        message=r".*epoch parameter.*scheduler\.step.*",
        category=UserWarning,
    )

    args = parse_args()
    cfg = TrainConfig()
    model_cfg = ModelConfig()
    options = apply_cli_overrides(cfg, args)

    set_seed(cfg.seed)
    device = get_device()
    print(f"Device: {device}")
    if device.type == "cuda":
        print(f"GPU   : {torch.cuda.get_device_name(0)}")
        print(f"VRAM  : {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
    print(f"Model : {model_cfg.model_name}")
    print(
        f"MixUp : {'ON' if options.use_mixup else 'OFF'} | "
        f"EMA: {'ON' if options.use_ema else 'OFF'}"
    )

    train_ds, train_loader = create_split_loader(
        cfg.data_dir,
        "train",
        CLASS_TO_IDX,
        cfg.batch_size,
        is_train=True,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
        image_size=model_cfg.image_size,
    )
    val_ds, val_loader = create_split_loader(
        cfg.data_dir,
        "val",
        CLASS_TO_IDX,
        cfg.batch_size,
        is_train=False,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
        image_size=model_cfg.image_size,
    )
    print(f"Train: {len(train_ds)} | Val: {len(val_ds)} | workers={cfg.num_workers}")

    tracker: ExperimentTracker = (
        NullTracker()
        if args.no_mlflow
        else MlflowTracker(
            tracking_uri=cfg.mlflow_tracking_uri,
            experiment=cfg.mlflow_experiment,
            run_name=cfg.mlflow_run_name,
        )
    )
    ctx = TrainingContext(
        cfg=cfg,
        model_cfg=model_cfg,
        options=options,
        device=device,
        train_loader=train_loader,
        val_loader=val_loader,
        classes=CLASSES,
        tracker=tracker,
    )
    run_training(ctx)


if __name__ == "__main__":
    main()
```

---

## `src/models/21_evaluate.py`

Size: 4,203 bytes

```python
"""Test-set evaluation with 4-view TTA, classification report, and confusion matrix.

Usage:
    poetry run python -m src.models.21_evaluate
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import classification_report, confusion_matrix

from src.models.config import CLASSES, MODELS_DIR, PROCESSED_DIR, ModelConfig
from src.models.dataset import create_split_loader
from src.models.model import get_device, load_model_from_checkpoint
from src.utils import DEFAULT_CHECKPOINT_PATH


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate model on test split with TTA.")
    parser.add_argument("--checkpoint", type=str, default=str(DEFAULT_CHECKPOINT_PATH))
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()

    device = get_device()
    print(f"Device: {device}")

    model_cfg = ModelConfig()
    model, classes, ckpt = load_model_from_checkpoint(
        Path(args.checkpoint),
        model_cfg,
        CLASSES,
        device,
    )
    print(f"Checkpoint: {args.checkpoint} (val_acc={ckpt.get('val_acc', '?')})")

    class_to_idx: dict[str, int] = {name: i for i, name in enumerate(classes)}
    idx_to_class: dict[int, str] = dict(enumerate(classes))

    test_ds, loader = create_split_loader(
        PROCESSED_DIR,
        "test",
        class_to_idx,
        args.batch_size,
        is_train=False,
        num_workers=2,
        image_size=model_cfg.image_size,
    )
    print(f"Test samples: {len(test_ds)}")

    preds_list: list[int] = []
    labels_list: list[int] = []
    with torch.inference_mode():
        for images, labels in loader:
            if (labels < 0).any():
                mask = labels >= 0
                if not mask.any():
                    continue
                images = images[mask]
                labels = labels[mask]
            images = images.to(device)

            h, w = images.shape[-2:]
            crop = int(h * 0.88)
            top = (h - crop) // 2
            left = (w - crop) // 2
            center_crop = images[..., top : top + crop, left : left + crop]
            center_crop = F.interpolate(
                center_crop, size=(h, w), mode="bilinear", align_corners=False
            )
            views = [
                images,
                torch.flip(images, dims=[3]),
                center_crop,
                torch.flip(center_crop, dims=[3]),
            ]
            with torch.amp.autocast(device_type=device.type, enabled=device.type == "cuda"):
                probs_list = [model(v).float().softmax(dim=1) for v in views]
            avg_probs = torch.stack(probs_list, dim=0).mean(dim=0)

            preds = avg_probs.argmax(dim=1)
            preds_list.extend(preds.cpu().tolist())
            labels_list.extend(labels.tolist())

    if not preds_list:
        raise RuntimeError("No valid test samples found for evaluation")

    all_preds = np.array(preds_list)
    all_labels = np.array(labels_list)

    acc = float(np.mean(all_preds == all_labels))
    print(f"\nTest accuracy: {acc:.4f}\n")

    class_indices = list(range(len(classes)))
    class_names = [idx_to_class[i] for i in class_indices]
    print(
        classification_report(
            all_labels,
            all_preds,
            labels=class_indices,
            target_names=class_names,
            zero_division=0,
        )
    )

    cm = confusion_matrix(all_labels, all_preds, labels=class_indices)
    fig, ax = plt.subplots(figsize=(20, 20))
    im = ax.imshow(cm, cmap="Blues")
    ax.set_xticks(class_indices)
    ax.set_yticks(class_indices)
    ax.set_xticklabels(class_names, rotation=90, fontsize=8)
    ax.set_yticklabels(class_names, fontsize=8)
    ax.set_xlabel("Predicted")
    ax.set_ylabel("True")
    ax.set_title(f"Confusion Matrix (acc={acc:.4f})")
    plt.colorbar(im, ax=ax)
    plt.tight_layout()

    out = MODELS_DIR / "confusion_matrix.png"
    plt.savefig(out, dpi=100)
    plt.close(fig)
    print(f"\nConfusion matrix saved: {out}")


if __name__ == "__main__":
    main()
```

---

## `src/models/22_explain.py`

Size: 5,446 bytes

```python
"""GradCAM explainability heatmap generator (CPU-friendly for low-VRAM GPUs).

Usage:
    CUDA_VISIBLE_DEVICES="" poetry run python -m src.models.22_explain --n-samples 8
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import torch
import torch.nn as nn
import torch.nn.functional as F

from src.models.config import CLASSES, MODELS_DIR, PROCESSED_DIR, ModelConfig
from src.models.dataset import create_split_loader
from src.models.model import get_device, get_target_layer, load_model_from_checkpoint
from src.utils import DEFAULT_CHECKPOINT_PATH


class GradCAM:
    """Minimal GradCAM attribution wrapper for convolutional layers."""

    def __init__(self, model: nn.Module, target_layer: nn.Module) -> None:
        self.model = model
        self.activations: torch.Tensor | None = None
        self.gradients: torch.Tensor | None = None
        self._hook_handle = target_layer.register_forward_hook(self._save_activation)

    def close(self) -> None:
        """Detach forward hook to prevent memory leaks."""
        self._hook_handle.remove()

    def __enter__(self) -> GradCAM:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _save_activation(
        self,
        module: nn.Module,
        inp: tuple[torch.Tensor, ...],
        out: torch.Tensor,
    ) -> None:
        self.activations = out.detach()
        if out.requires_grad:
            out.register_hook(self._save_gradient)

    def _save_gradient(self, grad: torch.Tensor) -> None:
        self.gradients = grad.detach()

    def generate(self, x: torch.Tensor, class_idx: torch.Tensor | None = None) -> torch.Tensor:
        """Compute normalized GradCAM heatmaps for input batch x."""
        self.model.zero_grad()
        out: torch.Tensor = self.model(x)
        target_idx: torch.Tensor = out.argmax(dim=1) if class_idx is None else class_idx

        scores = out.gather(1, torch.reshape(target_idx, (-1, 1))).squeeze(1)
        scores.sum().backward(retain_graph=False)

        if self.activations is None or self.gradients is None:
            raise RuntimeError("GradCAM hooks failed to capture activations or gradients")

        weights = self.gradients.mean(dim=(2, 3), keepdim=True)
        cam = F.relu((weights * self.activations).sum(dim=1))

        cam_flat = torch.flatten(cam, start_dim=1)
        cmin = cam_flat.min(dim=1, keepdim=True)[0].unsqueeze(-1)
        cmax = cam_flat.max(dim=1, keepdim=True)[0].unsqueeze(-1)
        return (cam - cmin) / (cmax - cmin + 1e-8)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GradCAM heatmaps on test samples.")
    parser.add_argument("--checkpoint", type=str, default=str(DEFAULT_CHECKPOINT_PATH))
    parser.add_argument("--n-samples", type=int, default=8)
    args = parser.parse_args()

    if args.n_samples < 1:
        raise ValueError(f"--n-samples must be >= 1, got {args.n_samples}")

    device = get_device()
    print(f"Device: {device}")

    model_cfg = ModelConfig()
    model, classes, ckpt = load_model_from_checkpoint(
        Path(args.checkpoint),
        model_cfg,
        CLASSES,
        device,
    )
    print(f"Checkpoint: {args.checkpoint} (val_acc={ckpt.get('val_acc', '?')})")

    class_to_idx: dict[str, int] = {name: i for i, name in enumerate(classes)}
    idx_to_class: dict[int, str] = dict(enumerate(classes))

    _, loader = create_split_loader(
        PROCESSED_DIR,
        "test",
        class_to_idx,
        args.n_samples,
        is_train=False,
        num_workers=0,
        image_size=model_cfg.image_size,
        shuffle=True,
    )
    images, labels = next(iter(loader))

    mask = labels >= 0
    images = images[mask]
    labels = labels[mask]
    if len(images) == 0:
        raise RuntimeError("No valid test samples found for GradCAM")
    print(f"Generating GradCAM for {len(images)} samples")

    target_layer = get_target_layer(model)
    with GradCAM(model, target_layer) as gradcam:
        cam = gradcam.generate(images.to(device))

    target_size = (model_cfg.image_size, model_cfg.image_size)
    cam_resized = (
        F.interpolate(cam.unsqueeze(1), size=target_size, mode="bilinear", align_corners=False)
        .squeeze(1)
        .cpu()
        .numpy()
    )

    n_plot = len(images)
    n_rows = (n_plot + 3) // 4
    fig, axes = plt.subplots(n_rows * 2, 4, figsize=(16, 4 * n_rows * 2))

    for idx in range(n_rows * 4):
        row = (idx // 4) * 2
        col = idx % 4
        if idx >= n_plot:
            axes[row, col].axis("off")
            axes[row + 1, col].axis("off")
            continue

        img = images[idx].cpu().permute(1, 2, 0).numpy()
        img = (img - img.min()) / (img.max() - img.min() + 1e-8)
        true_name = idx_to_class[int(labels[idx].item())]

        axes[row, col].imshow(img)
        axes[row, col].set_title(f"True: {true_name}", fontsize=8)
        axes[row, col].axis("off")

        axes[row + 1, col].imshow(img)
        axes[row + 1, col].imshow(cam_resized[idx], cmap="jet", alpha=0.5)
        axes[row + 1, col].set_title("GradCAM attribution", fontsize=8)
        axes[row + 1, col].axis("off")

    plt.tight_layout()
    out = MODELS_DIR / "gradcam_heatmap.png"
    plt.savefig(out, dpi=100, bbox_inches="tight")
    plt.close(fig)
    print(f"\nGradCAM heatmap saved: {out}")


if __name__ == "__main__":
    main()
```

---

## `src/models/23_tune.py`

Size: 5,295 bytes

```python
"""Optuna hyperparameter optimization compatible with 2 GB VRAM GPUs.

Usage:
    poetry run python -m src.models.23_tune --n-trials 5 --timeout 3600
"""

from __future__ import annotations

import argparse
import gc
import time

import mlflow
import optuna
import torch
from torch.amp import GradScaler
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR

from src.models.config import CLASS_TO_IDX, MODELS_DIR, ModelConfig, TrainConfig
from src.models.dataset import create_split_loader
from src.models.engine import evaluate, set_seed, train_one_epoch
from src.models.model import build_model, get_device

HPO_EPOCHS = 5


def objective(trial: optuna.Trial, cfg: TrainConfig, device: torch.device) -> float:
    """Evaluate a single Optuna hyperparameter trial."""
    lr = trial.suggest_float("lr", 1e-4, 3e-3, log=True)
    weight_decay = trial.suggest_float("weight_decay", 1e-6, 1e-3, log=True)
    batch_size = int(trial.suggest_categorical("batch_size", [4, 6, 8]))
    dropout = trial.suggest_float("dropout", 0.1, 0.4)

    model_cfg = ModelConfig()
    set_seed(cfg.seed)
    train_loader = None
    val_loader = None
    model = None
    optimizer = None
    scaler = None

    try:
        _, train_loader = create_split_loader(
            cfg.data_dir,
            "train",
            CLASS_TO_IDX,
            batch_size,
            is_train=True,
            num_workers=cfg.num_workers,
            pin_memory=cfg.pin_memory,
            image_size=model_cfg.image_size,
        )
        _, val_loader = create_split_loader(
            cfg.data_dir,
            "val",
            CLASS_TO_IDX,
            batch_size,
            is_train=False,
            num_workers=cfg.num_workers,
            pin_memory=cfg.pin_memory,
            image_size=model_cfg.image_size,
        )

        model = build_model(
            model_name=model_cfg.model_name,
            num_classes=model_cfg.num_classes,
            pretrained=True,
            dropout=dropout,
        ).to(device)
        criterion = torch.nn.CrossEntropyLoss(label_smoothing=cfg.label_smoothing)
        optimizer = AdamW(model.parameters(), lr=lr, weight_decay=weight_decay)
        scheduler = CosineAnnealingLR(optimizer, T_max=HPO_EPOCHS)
        scaler = GradScaler(device.type) if cfg.mixed_precision and device.type == "cuda" else None

        best_val_acc = 0.0
        for epoch in range(HPO_EPOCHS):
            train_one_epoch(
                model,
                train_loader,
                criterion,
                optimizer,
                scaler,
                device,
                cfg.grad_accum_steps,
                use_mixup=True,
            )
            _, val_acc = evaluate(model, val_loader, criterion, device)
            scheduler.step()
            best_val_acc = max(best_val_acc, val_acc)
            trial.report(val_acc, epoch)
            if trial.should_prune():
                raise optuna.TrialPruned()

        return best_val_acc
    finally:
        del model, optimizer, scaler, train_loader, val_loader
        gc.collect()
        if device.type == "cuda":
            torch.cuda.empty_cache()


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Optuna hyperparameter tuning.")
    parser.add_argument("--n-trials", type=int, default=20)
    parser.add_argument("--timeout", type=int, default=3600)
    args = parser.parse_args()

    cfg = TrainConfig()
    device = get_device()
    print(f"Device: {device}")
    if device.type == "cuda":
        print(f"GPU: {torch.cuda.get_device_name(0)}")

    mlflow.set_tracking_uri(cfg.mlflow_tracking_uri)
    mlflow.set_experiment(f"{cfg.mlflow_experiment}-optuna")

    run_name = f"optuna-hpo-{int(time.time())}"
    with mlflow.start_run(run_name=run_name):
        study = optuna.create_study(
            direction="maximize",
            pruner=optuna.pruners.MedianPruner(n_startup_trials=5, n_warmup_steps=1),
        )
        study.optimize(
            lambda t: objective(t, cfg, device),
            n_trials=args.n_trials,
            timeout=args.timeout,
        )

        completed = [t for t in study.trials if t.state == optuna.trial.TrialState.COMPLETE]
        if not completed:
            print("\nNo completed trials finished.")
            return

        print(f"\nBest trial: {study.best_trial.number}")
        print(f"Best val_acc: {study.best_value:.4f}")
        for k, v in study.best_params.items():
            print(f"  {k}: {v}")

        mlflow.log_params(study.best_params)
        mlflow.log_metric("best_val_acc", study.best_value)

        MODELS_DIR.mkdir(parents=True, exist_ok=True)
        best_config_path = MODELS_DIR / "best_hyperparams.txt"
        with best_config_path.open("w", encoding="utf-8") as f:
            f.write(f"# Optuna best trial: {study.best_trial.number}\n")
            f.write(f"# Best val_acc: {study.best_value:.4f}\n")
            f.write(f"# HPO epochs: {HPO_EPOCHS}, label_smoothing={cfg.label_smoothing}\n")
            for k, v in study.best_params.items():
                f.write(f"{k} = {v}\n")
        print(f"Saved: {best_config_path}")

        mlflow.log_artifact(str(best_config_path), artifact_path="hyperparams")


if __name__ == "__main__":
    main()
```

---

## `src/models/__init__.py`

Size: 0 bytes

_(empty file)_

```python

```

---

## `src/models/config.py`

Size: 2,602 bytes

```python
"""ChefAI model and training configurations."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from src.utils import (
    DEFAULT_CHECKPOINT_PATH,
    DEFAULT_SEED,
    MODELS_DIR,
    PROCESSED_DIR,
    RAW_DIR,
    list_class_dirs,
)

STAGING_DIR_NAMES: set[str] = {"removed", "removed_v1", "suspicious", "reports"}

FALLBACK_CLASSES: list[str] = [
    "avokado_tost",
    "baklava",
    "borek",
    "bulgur_pilavi",
    "domates_corbasi",
    "etli_nohut",
    "firin_sebze",
    "gozleme",
    "hamsi_tava",
    "izgara_tavuk",
    "karniyarik",
    "kek",
    "kisir",
    "kofte",
    "kurabiye",
    "kuru_fasulye",
    "lahmacun",
    "manti",
    "mercimek_corbasi",
    "midye",
    "omlet",
    "pankek",
    "patates_kizartmasi",
    "pirinc_pilavi",
    "pizza",
    "simit",
    "sutlac",
    "tavuk_suyu_corba",
    "yaprak_sarma",
    "zeytinyagli_fasulye",
]


def _discover_classes() -> list[str]:
    """Return sorted class names from data/raw/, fallback to default 30 classes."""
    classes = [p.name for p in list_class_dirs(RAW_DIR, exclude=STAGING_DIR_NAMES)]
    return classes if classes else sorted(FALLBACK_CLASSES)


CLASSES: list[str] = _discover_classes()
NUM_CLASSES = len(CLASSES)
CLASS_TO_IDX: dict[str, int] = {name: i for i, name in enumerate(CLASSES)}
IDX_TO_CLASS: dict[int, str] = dict(enumerate(CLASSES))


@dataclass
class ModelConfig:
    model_name: str = "tf_efficientnetv2_b0.in1k"
    num_classes: int = NUM_CLASSES
    pretrained: bool = True
    dropout: float = 0.2
    image_size: int = 224


@dataclass
class TrainConfig:
    # Data
    data_dir: Path = PROCESSED_DIR
    num_workers: int = 1  # Keep low to save RAM
    pin_memory: bool = False  # Avoid swap pressure on low-RAM hosts

    # Training
    epochs: int = 50
    batch_size: int = 8
    grad_accum_steps: int = 4  # Effective batch size = 32
    learning_rate: float = 1e-3
    weight_decay: float = 1e-5
    label_smoothing: float = 0.1
    early_stopping_patience: int = 12

    # Optimizations
    mixed_precision: bool = True

    # Paths
    output_dir: Path = MODELS_DIR
    checkpoint_name: str = DEFAULT_CHECKPOINT_PATH.name

    # MLflow
    mlflow_tracking_uri: str = field(
        default_factory=lambda: os.getenv("MLFLOW_TRACKING_URI", "http://localhost:5000")
    )
    mlflow_experiment: str = "chefai-food-classification"
    mlflow_run_name: str = ""

    # Seed
    seed: int = DEFAULT_SEED

    @property
    def checkpoint_path(self) -> Path:
        return self.output_dir / self.checkpoint_name
```

---

## `src/models/dataset.py`

Size: 3,929 bytes

```python
"""PyTorch Dataset and image transforms."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import torch
from PIL import Image
from torch.utils.data import DataLoader, Dataset
from torchvision import transforms

from src.utils import IMAGE_EXTENSIONS

IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]
VALID_EXT = IMAGE_EXTENSIONS - {".gif"}


def get_train_transforms(image_size: int = 224) -> transforms.Compose:
    return transforms.Compose(
        [
            transforms.RandomResizedCrop(image_size, scale=(0.70, 1.0)),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomRotation(10),
            transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.3),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
            transforms.RandomErasing(p=0.15, scale=(0.02, 0.15)),
        ]
    )


def get_eval_transforms(image_size: int = 224) -> transforms.Compose:
    return transforms.Compose(
        [
            transforms.Resize(int(image_size * 1.14)),
            transforms.CenterCrop(image_size),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
        ]
    )


class FoodDataset(Dataset):
    def __init__(
        self,
        root: Path,
        split: str,
        class_to_idx: dict[str, int],
        transform=None,
        image_size: int = 224,
    ):
        self.root = Path(root) / split
        self.class_to_idx = class_to_idx
        self.transform = transform
        self.image_size = image_size
        self.samples: list[tuple[Path, int]] = []

        if not self.root.exists():
            raise FileNotFoundError(f"Split directory not found: {self.root}")

        for class_name, label in class_to_idx.items():
            class_dir = self.root / class_name
            if not class_dir.exists():
                continue
            for img_path in sorted(class_dir.iterdir()):
                if img_path.is_file() and img_path.suffix.lower() in VALID_EXT:
                    self.samples.append((img_path, label))

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int):
        path, label = self.samples[idx]
        try:
            with Image.open(path) as img:
                if img.mode != "RGB":
                    img = img.convert("RGB")
                elif self.transform is None:
                    # Force pixel decode before context closes
                    img.load()
                if self.transform:
                    return self.transform(img), label
                return img, label
        except Exception:
            # Broken image skipped via -1 label
            return torch.zeros(3, self.image_size, self.image_size), -1


def create_split_loader(
    data_dir: Path,
    split: str,
    class_to_idx: dict[str, int],
    batch_size: int,
    *,
    is_train: bool = False,
    num_workers: int = 1,
    pin_memory: bool = False,
    image_size: int = 224,
    shuffle: bool | None = None,
    drop_last: bool | None = None,
) -> tuple[FoodDataset, DataLoader[Any]]:
    """Build FoodDataset and configured DataLoader for a split."""
    transform = get_train_transforms(image_size) if is_train else get_eval_transforms(image_size)
    dataset = FoodDataset(data_dir, split, class_to_idx, transform, image_size=image_size)
    persistent = num_workers > 0
    prefetch = 2 if num_workers > 0 else None
    loader: DataLoader[Any] = DataLoader(
        dataset,
        batch_size=batch_size,
        shuffle=is_train if shuffle is None else shuffle,
        drop_last=is_train if drop_last is None else drop_last,
        num_workers=num_workers,
        pin_memory=pin_memory,
        persistent_workers=persistent,
        prefetch_factor=prefetch,
    )
    return dataset, loader
```

---

## `src/models/engine.py`

Size: 7,564 bytes

```python
"""Shared training and evaluation loops, MixUp/CutMix, and EMA helpers."""

from __future__ import annotations

import random

import numpy as np
import torch
import torch.nn as nn
from torch.amp import GradScaler, autocast
from torch.utils.data import DataLoader

from src.models.model import freeze_batchnorm, get_classifier_module_ids


def set_seed(seed: int) -> None:
    """Set random seeds across Python, NumPy, and PyTorch."""
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


def mix_batch(
    images: torch.Tensor,
    labels: torch.Tensor,
    use_mixup: bool = True,
    use_cutmix: bool = True,
) -> tuple[torch.Tensor, torch.Tensor, tuple[torch.Tensor, float] | None]:
    """Apply MixUp or CutMix randomly (50/50 when both are enabled)."""
    if not use_mixup and not use_cutmix:
        return images, labels, None

    use_cut = use_cutmix and (not use_mixup or np.random.rand() < 0.5)

    if use_cut:
        lam = float(np.random.beta(1.0, 1.0))
        b, _, h, w = images.shape
        cut_rat = np.sqrt(1.0 - lam)
        cut_w = int(w * cut_rat)
        cut_h = int(h * cut_rat)
        cx = int(np.random.randint(w))
        cy = int(np.random.randint(h))
        x1 = int(np.clip(cx - cut_w // 2, 0, w))
        x2 = int(np.clip(cx + cut_w // 2, 0, w))
        y1 = int(np.clip(cy - cut_h // 2, 0, h))
        y2 = int(np.clip(cy + cut_h // 2, 0, h))
        index = torch.randperm(b, device=images.device)
        mixed = images.clone()
        mixed[:, :, y1:y2, x1:x2] = images[index, :, y1:y2, x1:x2]
        lam = 1.0 - ((x2 - x1) * (y2 - y1) / (w * h))
        return mixed, labels, (labels[index], lam)

    lam = float(np.random.beta(0.2, 0.2))
    b = images.size(0)
    index = torch.randperm(b, device=images.device)
    mixed = lam * images + (1.0 - lam) * images[index]
    return mixed, labels, (labels[index], lam)


def update_ema(
    ema_model: nn.Module,
    model: nn.Module,
    global_step: int,
    decay_max: float = 0.999,
) -> None:
    """Update exponential moving average weights with a smooth warmup decay."""
    decay = min(decay_max, 0.9 + 0.099 * min(1.0, global_step / 500.0))
    with torch.no_grad():
        ema_params: tuple[torch.Tensor, ...] = tuple(ema_model.parameters())
        model_params: tuple[torch.Tensor, ...] = tuple(model.parameters())
        if ema_params:
            # Batch parameter updates into fused multi-tensor kernels
            torch._foreach_mul_(ema_params, decay)
            torch._foreach_add_(ema_params, model_params, alpha=1.0 - decay)
        for ema_b, b in zip(ema_model.buffers(), model.buffers(), strict=False):
            ema_b.copy_(b)


def train_one_epoch(
    model: nn.Module,
    loader: DataLoader[tuple[torch.Tensor, torch.Tensor]],
    criterion: nn.Module,
    optimizer: torch.optim.Optimizer,
    scaler: GradScaler | None,
    device: torch.device,
    accum_steps: int,
    use_mixup: bool = True,
    ema_model: nn.Module | None = None,
    global_step: int = 0,
    backbone_frozen: bool = False,
) -> tuple[float, float, int]:
    """Run one training epoch with optional AMP, MixUp/CutMix, and EMA updates."""
    model.train()
    if backbone_frozen:
        head_module_ids = get_classifier_module_ids(model)
        for _, module in model.named_modules():
            if id(module) not in head_module_ids:
                module.eval()
    else:
        freeze_batchnorm(model, freeze_momentum=False)

    accum_steps = max(1, accum_steps)
    # Accumulate metrics on device to avoid per-batch GPU sync stalls
    running_loss = torch.zeros((), device=device, dtype=torch.float64)
    running_correct = torch.zeros((), device=device, dtype=torch.float64)
    total = 0
    optimizer.zero_grad(set_to_none=True)
    num_batches = len(loader)
    has_pending_grads = False

    def _step_optimizer() -> None:
        nonlocal global_step, has_pending_grads
        if scaler is not None:
            scaler.step(optimizer)
            scaler.update()
        else:
            optimizer.step()
        optimizer.zero_grad(set_to_none=True)
        has_pending_grads = False
        if ema_model is not None:
            update_ema(ema_model, model, global_step=global_step)
            global_step += 1

    for step, (images, labels) in enumerate(loader):
        if (labels < 0).any():
            mask = labels >= 0
            if not mask.any():
                continue
            images = images[mask]
            labels = labels[mask]
        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        if use_mixup:
            mixed_images, _, mix_info = mix_batch(images, labels, use_mixup=True, use_cutmix=True)
        else:
            mixed_images, mix_info = images, None

        with autocast(device_type=device.type, enabled=scaler is not None):
            logits = model(mixed_images)
            if mix_info is not None:
                labels_b, lam = mix_info
                loss = lam * criterion(logits, labels) + (1.0 - lam) * criterion(logits, labels_b)
            else:
                loss = criterion(logits, labels)
            loss = loss / accum_steps

        if scaler is not None:
            scaler.scale(loss).backward()
        else:
            loss.backward()
        has_pending_grads = True

        is_last = (step + 1) == num_batches
        if (step + 1) % accum_steps == 0 or is_last:
            _step_optimizer()

        with torch.no_grad():
            batch_n = images.size(0)
            running_loss += loss.detach() * (accum_steps * batch_n)
            preds = logits.argmax(dim=1)
            if mix_info is not None:
                labels_b, lam = mix_info
                running_correct += (
                    lam * (preds == labels).float() + (1.0 - lam) * (preds == labels_b).float()
                ).sum()
            else:
                running_correct += (preds == labels).sum()
            total += int(batch_n)

    if has_pending_grads:
        _step_optimizer()

    total_loss = float(running_loss.item())
    correct = float(running_correct.item())
    return total_loss / max(total, 1), correct / max(total, 1), global_step


@torch.inference_mode()
def evaluate(
    model: nn.Module,
    loader: DataLoader[tuple[torch.Tensor, torch.Tensor]],
    criterion: nn.Module,
    device: torch.device,
) -> tuple[float, float]:
    """Evaluate model loss and top-1 accuracy over a validation or test DataLoader."""
    model.eval()
    running_loss = torch.zeros((), device=device, dtype=torch.float64)
    running_correct = torch.zeros((), device=device, dtype=torch.int64)
    total = 0

    for images, labels in loader:
        if (labels < 0).any():
            mask = labels >= 0
            if not mask.any():
                continue
            images = images[mask]
            labels = labels[mask]
        images = images.to(device, non_blocking=True)
        labels = labels.to(device, non_blocking=True)

        with autocast(device_type=device.type, enabled=device.type == "cuda"):
            logits = model(images)
        loss = criterion(logits.float(), labels)
        batch_n = images.size(0)
        running_loss += loss.detach() * batch_n
        running_correct += (logits.argmax(dim=1) == labels).sum()
        total += int(batch_n)

    total_loss = float(running_loss.item())
    correct = int(running_correct.item())
    return total_loss / max(total, 1), correct / max(total, 1)
```

---

## `src/models/model.py`

Size: 4,581 bytes

```python
"""EfficientNetV2-B0 model definition and checkpoint helpers."""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

import timm
import torch
import torch.nn as nn

from src.models.config import ModelConfig

HEAD_PREFIXES: tuple[str, ...] = ("classifier", "head", "fc")


def get_device() -> torch.device:
    """Return CUDA device when available, otherwise CPU."""
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def build_model(
    model_name: str = "tf_efficientnetv2_b0.in1k",
    num_classes: int = 30,
    pretrained: bool = True,
    dropout: float = 0.2,
) -> nn.Module:
    """Build a timm classification backbone with custom class count and dropout."""
    return timm.create_model(
        model_name,
        pretrained=pretrained,
        num_classes=num_classes,
        drop_rate=dropout,
    )


def get_target_layer(model: nn.Module) -> nn.Module:
    """Return the last convolutional layer for GradCAM or attribution."""
    conv_head = getattr(model, "conv_head", None)
    if isinstance(conv_head, nn.Module):
        return conv_head
    features = getattr(model, "features", None)
    if isinstance(features, nn.Sequential | nn.ModuleList) and len(features) > 0:
        return cast(nn.Module, features[-1])
    raise ValueError("Target convolutional layer not found")


def get_classifier_params(model: nn.Module) -> list[nn.Parameter]:
    """Return classifier head parameters across timm backbones."""
    try:
        head: nn.Module = model.get_classifier()  # type: ignore[operator]
        return list(head.parameters())
    except AttributeError:
        return [p for n, p in model.named_parameters() if n.startswith(HEAD_PREFIXES)]


def get_classifier_module_ids(model: nn.Module) -> set[int]:
    """Return object IDs of modules inside classifier head."""
    try:
        head: nn.Module = model.get_classifier()  # type: ignore[operator]
        return {id(m) for m in head.modules()}
    except AttributeError:
        return {id(m) for n, m in model.named_modules() if n.startswith(HEAD_PREFIXES)}


def freeze_batchnorm(model: nn.Module, freeze_momentum: bool = False) -> int:
    """Set BatchNorm layers to eval mode and optionally zero momentum."""
    count = 0
    for module in model.modules():
        if isinstance(module, nn.BatchNorm1d | nn.BatchNorm2d):
            module.eval()
            if freeze_momentum:
                module.momentum = 0.0
            count += 1
    return count


def save_checkpoint(
    path: Path,
    model: nn.Module,
    epoch: int,
    val_acc: float,
    train_acc: float,
    classes: list[str],
) -> None:
    """Save model weights and metadata checkpoint."""
    path.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "epoch": epoch,
            "model_state": model.state_dict(),
            "val_acc": val_acc,
            "train_acc": train_acc,
            "num_classes": len(classes),
            "classes": classes,
        },
        path,
    )


def load_checkpoint_dict(
    path: Path,
    map_location: str | torch.device = "cpu",
) -> dict[str, Any]:
    """Load and validate checkpoint dictionary safely from path."""
    ckpt = torch.load(path, map_location=map_location, weights_only=True)
    if not isinstance(ckpt, dict):
        raise ValueError(f"Invalid checkpoint format in {path}: expected dict")
    return ckpt


def load_model_from_checkpoint(
    path: Path,
    model_cfg: ModelConfig,
    fallback_classes: list[str],
    device: torch.device,
) -> tuple[nn.Module, list[str], dict[str, Any]]:
    """Load eval-ready model and class list from checkpoint."""
    ckpt = load_checkpoint_dict(path, map_location=device)
    if "model_state" not in ckpt:
        raise ValueError(f"Checkpoint missing 'model_state': {path}")

    ckpt_classes = ckpt.get("classes")
    if isinstance(ckpt_classes, list) and ckpt_classes:
        classes = [str(c) for c in ckpt_classes]
        num_classes = len(classes)
    else:
        classes = list(fallback_classes)
        num_classes = int(ckpt.get("num_classes", len(classes)))
        if num_classes != len(classes):
            raise ValueError(
                f"Class count mismatch in {path}: checkpoint={num_classes}, fallback={len(classes)}"
            )

    model = build_model(
        model_name=model_cfg.model_name,
        num_classes=num_classes,
        pretrained=False,
        dropout=model_cfg.dropout,
    )
    model.load_state_dict(ckpt["model_state"])
    return model.to(device).eval(), classes, ckpt
```

---

## `src/models/trainer.py`

Size: 14,795 bytes

```python
"""Modular training orchestration and injectable tracking abstractions."""

from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Protocol

import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn
from torch.amp import GradScaler
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR, LinearLR, LRScheduler, SequentialLR
from torch.optim.swa_utils import AveragedModel, update_bn
from torch.utils.data import DataLoader

from src.models.config import ModelConfig, TrainConfig
from src.models.engine import evaluate, train_one_epoch
from src.models.model import (
    build_model,
    freeze_batchnorm,
    get_classifier_params,
    load_model_from_checkpoint,
    save_checkpoint,
)


@dataclass(frozen=True)
class TrainOptions:
    """Optional training regularizers and freezing schedule."""

    use_mixup: bool = True
    use_ema: bool = True
    freeze_epochs: int = 3


@dataclass(frozen=True)
class AccMetrics:
    """Epoch accuracy pair for checkpoint comparison."""

    val_acc: float
    train_acc: float


@dataclass(frozen=True)
class FinalRunArtifact:
    """Final metrics and artifacts exported after training."""

    best_val_acc: float
    best_path: Path
    model: nn.Module
    model_name: str


class ExperimentTracker(Protocol):
    """Experiment tracking interface for training runs."""

    def start(self, params: dict[str, Any]) -> None:
        """Start experiment run and log hyperparameters."""

    def log_metrics(self, metrics: dict[str, float], step: int) -> None:
        """Record per-epoch metrics."""

    def log_final(self, artifact: FinalRunArtifact) -> None:
        """Record best metric and model artifacts."""

    def finish(self) -> None:
        """Close active tracking run."""


class NullTracker:
    """No-op experiment tracker for local runs and tests."""

    def start(self, params: dict[str, Any]) -> None:
        pass

    def log_metrics(self, metrics: dict[str, float], step: int) -> None:
        pass

    def log_final(self, artifact: FinalRunArtifact) -> None:
        pass

    def finish(self) -> None:
        pass


class MlflowTracker:
    """MLflow experiment tracker implementation."""

    def __init__(self, tracking_uri: str, experiment: str, run_name: str = "") -> None:
        self._tracking_uri = tracking_uri
        self._experiment = experiment
        self._run_name = run_name

    def start(self, params: dict[str, Any]) -> None:
        """Initialize MLflow run and log hyperparameters."""
        mlflow.set_tracking_uri(self._tracking_uri)
        mlflow.set_experiment(self._experiment)
        mlflow.start_run(run_name=self._run_name or None)
        mlflow.log_params(params)

    def log_metrics(self, metrics: dict[str, float], step: int) -> None:
        """Log epoch metrics to MLflow."""
        mlflow.log_metrics(metrics, step=step)

    def log_final(self, artifact: FinalRunArtifact) -> None:
        """Log best accuracy, checkpoint artifact, and model."""
        mlflow.log_metric("best_val_acc", artifact.best_val_acc)
        try:
            mlflow.log_artifact(str(artifact.best_path), artifact_path="checkpoint")
            mlflow.pytorch.log_model(
                artifact.model,
                "model",
                registered_model_name=f"chefai-{artifact.model_name}",
            )
            print("MLflow artifact and champion model logged.")
        except Exception as e:
            print(f"WARN: MLflow artifact upload failed (local checkpoint safe): {e}")

    def finish(self) -> None:
        """End active MLflow run."""
        mlflow.end_run()


@dataclass
class TrainingContext:
    """Injected configuration, loaders, and dependencies for training."""

    cfg: TrainConfig
    model_cfg: ModelConfig
    options: TrainOptions
    device: torch.device
    train_loader: DataLoader[Any]
    val_loader: DataLoader[Any]
    classes: list[str]
    tracker: ExperimentTracker


@dataclass
class _LoopState:
    model: nn.Module
    ema_model: nn.Module | None
    criterion: nn.Module
    optimizer: torch.optim.Optimizer
    scheduler: LRScheduler
    scaler: GradScaler | None
    swa_model: AveragedModel | None = None
    best_val_acc: float = -1.0
    best_train_acc: float = -1.0
    patience_counter: int = 0
    global_step: int = 0


def build_ema_model(model: nn.Module, model_cfg: ModelConfig, device: torch.device) -> nn.Module:
    """Create frozen EMA copy matching base model weights."""
    ema_model = build_model(
        model_name=model_cfg.model_name,
        num_classes=model_cfg.num_classes,
        pretrained=False,
        dropout=model_cfg.dropout,
    ).to(device)
    ema_model.load_state_dict(model.state_dict())
    for p in ema_model.parameters():
        p.requires_grad = False
    return ema_model


def freeze_backbone(model: nn.Module) -> tuple[int, int]:
    """Freeze all non-classifier parameters and return counts."""
    head_param_ids = {id(p) for p in get_classifier_params(model)}
    frozen = trainable = 0
    for p in model.parameters():
        if id(p) in head_param_ids:
            p.requires_grad = True
            trainable += 1
        else:
            p.requires_grad = False
            frozen += 1
    return frozen, trainable


def unfreeze_backbone(
    model: nn.Module,
    cfg: TrainConfig,
    remaining_epochs: int,
) -> tuple[AdamW, CosineAnnealingLR, int]:
    """Unfreeze backbone with 10x lower LR and frozen BatchNorm."""
    for p in model.parameters():
        p.requires_grad = True
    head_params = get_classifier_params(model)
    head_ids = {id(p) for p in head_params}
    backbone_params = [p for p in model.parameters() if id(p) not in head_ids]

    optimizer = AdamW(
        [
            {"params": backbone_params, "lr": cfg.learning_rate * 0.1},
            {"params": head_params, "lr": cfg.learning_rate},
        ],
        weight_decay=cfg.weight_decay,
    )
    scheduler = CosineAnnealingLR(optimizer, T_max=max(remaining_epochs, 1))
    bn_frozen = freeze_batchnorm(model, freeze_momentum=True)
    return optimizer, scheduler, bn_frozen


def build_scheduler(
    optimizer: torch.optim.Optimizer,
    total_epochs: int,
    freeze_epochs: int,
) -> LRScheduler:
    """Build Cosine or Warmup+Cosine LR scheduler."""
    if freeze_epochs > 0:
        print(f"LR schedule: Cosine (T_max={total_epochs})")
        return CosineAnnealingLR(optimizer, T_max=max(total_epochs, 1))

    warmup_epochs = max(1, min(2, total_epochs // 10))
    warmup_sched = LinearLR(optimizer, start_factor=0.5, total_iters=warmup_epochs)
    cosine_sched = CosineAnnealingLR(optimizer, T_max=max(total_epochs - warmup_epochs, 1))
    print(f"LR schedule: Warmup({warmup_epochs}) + Cosine")
    return SequentialLR(
        optimizer,
        schedulers=[warmup_sched, cosine_sched],
        milestones=[warmup_epochs],
    )


def evaluate_improvement(candidate: AccMetrics, best: AccMetrics) -> tuple[bool, bool]:
    """Return (is_improvement, is_tie_break) comparing candidate to best."""
    is_improvement = candidate.val_acc > best.val_acc
    is_tie_break = (candidate.val_acc == best.val_acc) and (candidate.train_acc > best.train_acc)
    return is_improvement, is_tie_break


def resolve_export_model(
    best_path: Path,
    model_cfg: ModelConfig,
    classes: list[str],
) -> nn.Module:
    """Load best local checkpoint on CPU or build fallback model."""
    if best_path.exists():
        model, _, _ = load_model_from_checkpoint(
            best_path,
            model_cfg,
            classes,
            torch.device("cpu"),
        )
        return model

    fallback = build_model(
        model_name=model_cfg.model_name,
        num_classes=model_cfg.num_classes,
        pretrained=False,
        dropout=model_cfg.dropout,
    )
    return fallback.eval()


def _init_loop_state(ctx: TrainingContext) -> _LoopState:
    model = build_model(
        model_name=ctx.model_cfg.model_name,
        num_classes=ctx.model_cfg.num_classes,
        pretrained=ctx.model_cfg.pretrained,
        dropout=ctx.model_cfg.dropout,
    ).to(ctx.device)

    ema_model = build_ema_model(model, ctx.model_cfg, ctx.device) if ctx.options.use_ema else None
    criterion = nn.CrossEntropyLoss(label_smoothing=ctx.cfg.label_smoothing)
    optimizer = AdamW(
        model.parameters(),
        lr=ctx.cfg.learning_rate,
        weight_decay=ctx.cfg.weight_decay,
    )
    scaler = (
        GradScaler(ctx.device.type)
        if ctx.cfg.mixed_precision and ctx.device.type == "cuda"
        else None
    )

    if ctx.options.freeze_epochs > 0:
        frozen, trainable = freeze_backbone(model)
        print(
            f"Backbone frozen: {frozen} params, {trainable} head params "
            f"({ctx.options.freeze_epochs} epochs)"
        )

    scheduler = build_scheduler(optimizer, ctx.cfg.epochs, ctx.options.freeze_epochs)
    return _LoopState(
        model=model,
        ema_model=ema_model,
        criterion=criterion,
        optimizer=optimizer,
        scheduler=scheduler,
        scaler=scaler,
    )


def _build_run_params(ctx: TrainingContext) -> dict[str, Any]:
    return {
        "epochs": ctx.cfg.epochs,
        "batch_size": ctx.cfg.batch_size,
        "grad_accum_steps": ctx.cfg.grad_accum_steps,
        "learning_rate": ctx.cfg.learning_rate,
        "weight_decay": ctx.cfg.weight_decay,
        "model": ctx.model_cfg.model_name,
        "mixed_precision": ctx.cfg.mixed_precision,
        "num_classes": ctx.model_cfg.num_classes,
        "label_smoothing": ctx.cfg.label_smoothing,
        "mixup": ctx.options.use_mixup,
        "ema": ctx.options.use_ema,
        "freeze_epochs": ctx.options.freeze_epochs,
    }


def _run_epoch_step(ctx: TrainingContext, state: _LoopState, epoch: int) -> bool:
    freeze_epochs = ctx.options.freeze_epochs
    if freeze_epochs > 0 and epoch == freeze_epochs:
        optimizer, scheduler, bn_frozen = unfreeze_backbone(
            state.model,
            ctx.cfg,
            ctx.cfg.epochs - epoch,
        )
        state.optimizer = optimizer
        state.scheduler = scheduler
        print(
            f"Backbone unfrozen (epoch {epoch + 1}): "
            f"backbone_lr={ctx.cfg.learning_rate * 0.1:.1e}, "
            f"head_lr={ctx.cfg.learning_rate:.1e}, bn_frozen={bn_frozen}"
        )

    t0 = time.time()
    train_loss, train_acc, state.global_step = train_one_epoch(
        state.model,
        ctx.train_loader,
        state.criterion,
        state.optimizer,
        state.scaler,
        ctx.device,
        ctx.cfg.grad_accum_steps,
        use_mixup=ctx.options.use_mixup,
        ema_model=state.ema_model,
        global_step=state.global_step,
        backbone_frozen=(freeze_epochs > 0 and epoch < freeze_epochs),
    )

    val_model = state.ema_model if state.ema_model is not None else state.model
    val_loss, val_acc = evaluate(val_model, ctx.val_loader, state.criterion, ctx.device)
    state.scheduler.step()
    elapsed = time.time() - t0
    lr = float(state.optimizer.param_groups[0]["lr"])

    print(
        f"Epoch {epoch + 1:02d}/{ctx.cfg.epochs} | "
        f"train_loss={train_loss:.4f} train_acc={train_acc:.4f} | "
        f"val_loss={val_loss:.4f} val_acc={val_acc:.4f} | "
        f"lr={lr:.2e} | {elapsed:.1f}s"
    )

    ctx.tracker.log_metrics(
        {
            "train_loss": train_loss,
            "train_acc": train_acc,
            "val_loss": val_loss,
            "val_acc": val_acc,
            "lr": lr,
        },
        step=epoch,
    )

    if ctx.cfg.epochs > 10:
        swa_start = max(ctx.options.freeze_epochs + 1, ctx.cfg.epochs - 10)
        if epoch == swa_start:
            state.swa_model = AveragedModel(val_model)
            print(f"SWA started (epoch {epoch + 1})")
        elif epoch > swa_start and state.swa_model is not None:
            state.swa_model.update_parameters(val_model)

    is_improvement, is_tie_break = evaluate_improvement(
        AccMetrics(val_acc=val_acc, train_acc=train_acc),
        AccMetrics(val_acc=state.best_val_acc, train_acc=state.best_train_acc),
    )
    if is_improvement or is_tie_break:
        if is_improvement:
            state.best_val_acc = val_acc
            print(f"  New best model: {ctx.cfg.checkpoint_path}")
        else:
            print(f"  Tie-break best model (train_acc={train_acc:.4f})")
        state.best_train_acc = train_acc
        state.patience_counter = 0
        save_checkpoint(
            ctx.cfg.checkpoint_path,
            val_model,
            epoch=epoch,
            val_acc=val_acc,
            train_acc=train_acc,
            classes=ctx.classes,
        )
        return False

    state.patience_counter += 1
    if state.patience_counter >= ctx.cfg.early_stopping_patience:
        print(f"Early stopping ({state.patience_counter} epochs without improvement)")
        return True
    return False


def _finalize_swa(ctx: TrainingContext, state: _LoopState) -> float:
    if state.swa_model is None or len(ctx.train_loader) == 0:
        return state.best_val_acc

    print("Updating SWA BatchNorm statistics...")
    update_bn(ctx.train_loader, state.swa_model, device=ctx.device)
    _, raw_swa_acc = evaluate(state.swa_model, ctx.val_loader, state.criterion, ctx.device)
    swa_val_acc = float(raw_swa_acc)
    print(f"SWA val_acc: {swa_val_acc:.4f}")
    if swa_val_acc > state.best_val_acc:
        save_checkpoint(
            ctx.cfg.checkpoint_path,
            state.swa_model.module,
            epoch=ctx.cfg.epochs - 1,
            val_acc=swa_val_acc,
            train_acc=0.0,
            classes=ctx.classes,
        )
        print(f"SWA checkpoint saved: {ctx.cfg.checkpoint_path}")
        return swa_val_acc
    return state.best_val_acc


def run_training(ctx: TrainingContext) -> float:
    """Execute full training, SWA, checkpointing, and tracking lifecycle."""
    ctx.cfg.output_dir.mkdir(parents=True, exist_ok=True)
    state = _init_loop_state(ctx)
    ctx.tracker.start(_build_run_params(ctx))

    try:
        for epoch in range(ctx.cfg.epochs):
            if _run_epoch_step(ctx, state, epoch):
                break

        print(f"\nBest val_acc: {state.best_val_acc:.4f}")
        best_val_acc = _finalize_swa(ctx, state)
        export_model = resolve_export_model(ctx.cfg.checkpoint_path, ctx.model_cfg, ctx.classes)
        ctx.tracker.log_final(
            FinalRunArtifact(
                best_val_acc=best_val_acc,
                best_path=ctx.cfg.checkpoint_path,
                model=export_model,
                model_name=ctx.model_cfg.model_name,
            )
        )
        return best_val_acc
    finally:
        ctx.tracker.finish()
```

---

## `src/utils.py`

Size: 3,230 bytes

```python
"""Shared filesystem, image discovery, and safe file operation utilities."""

from __future__ import annotations

import shutil
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
BROKEN_DIR = DATA_DIR / "brokendata"
EXTRA_DIR = DATA_DIR / "extradata"
REPORT_DIR = DATA_DIR / "reports"
MODELS_DIR = PROJECT_ROOT / "models"

IMAGE_EXTENSIONS: set[str] = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}
SPLITS: tuple[str, ...] = ("train", "val", "test")
DEFAULT_SEED: int = 42
DEFAULT_CHECKPOINT_PATH: Path = MODELS_DIR / "best_model.pt"


def list_class_dirs(base_dir: Path, exclude: set[str] | None = None) -> list[Path]:
    """Return sorted non-hidden class directories inside base_dir."""
    if not base_dir.exists() or not base_dir.is_dir():
        return []
    ignored = exclude or set()
    return sorted(
        p
        for p in base_dir.iterdir()
        if p.is_dir() and not p.name.startswith((".", "_")) and p.name not in ignored
    )


def list_images(folder: Path) -> list[Path]:
    """Return sorted image file paths inside a directory."""
    if not folder.exists() or not folder.is_dir():
        return []
    return sorted(
        p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )


def count_images(folder: Path) -> int:
    """Return total image count inside a directory."""
    return len(list_images(folder))


def folder_size_bytes(folder: Path) -> int:
    """Return recursive total size of files in bytes."""
    if not folder.exists():
        return 0
    total = 0
    for p in folder.rglob("*"):
        if p.is_file():
            try:
                total += p.stat().st_size
            except OSError:
                pass
    return total


def human_mb(n_bytes: int) -> str:
    """Format bytes in megabytes with one decimal place."""
    return f"{n_bytes / (1024 * 1024):.1f} MB"


def resolve_unique_path(target_dir: Path, filename: str) -> Path:
    """Return a non-colliding file path inside target_dir."""
    candidate = target_dir / filename
    if not candidate.exists():
        return candidate

    src_path = Path(filename)
    stem = src_path.stem
    suffix = src_path.suffix
    idx = 1
    while (target_dir / f"{stem}_{idx}{suffix}").exists():
        idx += 1
    return target_dir / f"{stem}_{idx}{suffix}"


def safe_move(src: Path, dst_dir: Path) -> Path | None:
    """Move src into dst_dir without overwriting existing files."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    target = resolve_unique_path(dst_dir, src.name)
    try:
        shutil.move(str(src), str(target))
        return target
    except Exception as e:
        print(f"  MOVE ERROR: {src.name}: {e}")
        return None


def safe_copy(src: Path, dst_dir: Path) -> Path | None:
    """Copy src into dst_dir without overwriting existing files."""
    dst_dir.mkdir(parents=True, exist_ok=True)
    target = resolve_unique_path(dst_dir, src.name)
    try:
        shutil.copy2(str(src), str(target))
        return target
    except Exception as e:
        print(f"  COPY ERROR: {src.name}: {e}")
        return None
```

---

## `tests/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `tests/__init__.py`

Size: 0 bytes

_(empty file)_

```python

```

---

## `tests/test_api.py`

Size: 3,835 bytes

```python
from __future__ import annotations

import asyncio
import io

import pytest
import torch
import torch.nn as nn
from fastapi import HTTPException, UploadFile
from PIL import Image
from starlette.datastructures import Headers

from src.api import main as api_main
from src.api.allergens import normalize_allergen_key


class _StubModel(nn.Module):
    def __init__(self, target_idx: int, num_classes: int) -> None:
        super().__init__()
        self.target_idx = target_idx
        self.num_classes = num_classes

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        logits = torch.full((x.size(0), self.num_classes), -5.0, device=x.device)
        logits[:, self.target_idx] = 5.0
        return logits


def _make_upload(data: bytes, content_type: str = "image/jpeg") -> UploadFile:
    headers = Headers({"content-type": content_type})
    return UploadFile(file=io.BytesIO(data), filename="test.jpg", headers=headers)


def _sample_jpeg_bytes() -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 64), color=(120, 80, 40)).save(buf, format="JPEG")
    return buf.getvalue()


@pytest.mark.parametrize(
    ("raw_key", "expected"),
    [
        ("Süt", "sut"),
        ("Fındık", "findik"),
        (" GLUTEN ", "gluten"),
        ("ÇĞIÖŞÜ", "cgiosu"),
    ],
)
def test_normalize_allergen_key(raw_key: str, expected: str) -> None:
    assert normalize_allergen_key(raw_key) == expected


def test_load_image_rejects_invalid_and_oversized() -> None:
    bad_type = _make_upload(b"abc", content_type="text/plain")
    with pytest.raises(HTTPException) as exc_type:
        asyncio.run(api_main._load_image(bad_type))
    assert exc_type.value.status_code == 400

    empty_file = _make_upload(b"")
    with pytest.raises(HTTPException) as exc_empty:
        asyncio.run(api_main._load_image(empty_file))
    assert exc_empty.value.status_code == 400

    oversized = _make_upload(b"x" * (api_main.MAX_UPLOAD_BYTES + 1))
    with pytest.raises(HTTPException) as exc_big:
        asyncio.run(api_main._load_image(oversized))
    assert exc_big.value.status_code == 413


def test_predict_and_check_allergy(monkeypatch: pytest.MonkeyPatch) -> None:
    classes = ["baklava", "firin_sebze", "omlet"]
    monkeypatch.setattr(api_main, "IDX_TO_CLASS_ACTIVE", dict(enumerate(classes)))
    monkeypatch.setattr(api_main, "MODEL", _StubModel(target_idx=0, num_classes=len(classes)))

    pred = asyncio.run(api_main.predict(_make_upload(_sample_jpeg_bytes())))
    assert pred.class_name == "baklava"
    assert len(pred.top5) == 3

    unsafe_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="Süt,fındık")
    )
    assert unsafe_res.safe is False
    assert len(unsafe_res.warnings) == 2

    safe_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="balik")
    )
    assert safe_res.safe is True
    assert safe_res.warnings == []
    assert safe_res.unknown_allergens == []

    unknown_res = asyncio.run(
        api_main.check_allergy(_make_upload(_sample_jpeg_bytes()), allergens="kivi")
    )
    assert unknown_res.safe is False
    assert unknown_res.warnings == []
    assert unknown_res.unknown_allergens == ["kivi"]


def test_health_reports_weights_status(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(api_main, "MODEL", _StubModel(target_idx=0, num_classes=3))
    monkeypatch.setattr(api_main, "WEIGHTS_LOADED", False)
    status_fallback = asyncio.run(api_main.health())
    assert status_fallback["status"] == "ok"
    assert status_fallback["model_loaded"] is True
    assert status_fallback["weights_loaded"] is False

    monkeypatch.setattr(api_main, "WEIGHTS_LOADED", True)
    status_ready = asyncio.run(api_main.health())
    assert status_ready["weights_loaded"] is True
```

---

## `tests/test_models.py`

Size: 3,825 bytes

```python
from __future__ import annotations

from pathlib import Path

import pytest
import torch
from torch.utils.data import DataLoader, TensorDataset

from src.models.config import ModelConfig, TrainConfig
from src.models.engine import evaluate, mix_batch, train_one_epoch
from src.models.model import (
    build_model,
    load_model_from_checkpoint,
    save_checkpoint,
)
from src.models.trainer import (
    AccMetrics,
    NullTracker,
    TrainingContext,
    TrainOptions,
    evaluate_improvement,
    run_training,
)


def test_save_and_load_checkpoint(tmp_path: Path) -> None:
    classes = ["baklava", "borek", "kofte", "pizza"]
    cfg = ModelConfig(num_classes=len(classes), pretrained=False, image_size=64)
    model = build_model(
        model_name=cfg.model_name,
        num_classes=cfg.num_classes,
        pretrained=False,
    )
    ckpt_path = tmp_path / "model.pt"
    save_checkpoint(ckpt_path, model, epoch=2, val_acc=0.85, train_acc=0.90, classes=classes)

    loaded, loaded_classes, ckpt = load_model_from_checkpoint(
        ckpt_path, cfg, classes, torch.device("cpu")
    )
    assert loaded_classes == classes
    assert ckpt["val_acc"] == pytest.approx(0.85)
    out = loaded(torch.randn(1, 3, 64, 64))
    assert out.shape == (1, len(classes))


def test_mix_batch_preserves_shape() -> None:
    images = torch.randn(4, 3, 32, 32)
    labels = torch.tensor([0, 1, 2, 3])

    plain_x, plain_y, info = mix_batch(images, labels, use_mixup=False, use_cutmix=False)
    assert info is None
    assert torch.equal(plain_x, images)
    assert torch.equal(plain_y, labels)

    mixed_x, _, mix_info = mix_batch(images, labels, use_mixup=True, use_cutmix=True)
    assert mix_info is not None
    assert mixed_x.shape == images.shape


def test_evaluate_improvement_tie_break() -> None:
    best = AccMetrics(val_acc=0.80, train_acc=0.70)
    assert evaluate_improvement(AccMetrics(val_acc=0.85, train_acc=0.60), best) == (True, False)
    assert evaluate_improvement(AccMetrics(val_acc=0.80, train_acc=0.75), best) == (False, True)
    assert evaluate_improvement(AccMetrics(val_acc=0.75, train_acc=0.90), best) == (False, False)


def test_train_one_epoch_and_run_training(tmp_path: Path) -> None:
    classes = ["baklava", "borek", "kofte", "pizza"]
    images = torch.randn(8, 3, 64, 64)
    labels = torch.tensor([0, 1, 2, 3, 0, 1, 2, 3])
    loader: DataLoader[tuple[torch.Tensor, torch.Tensor]] = DataLoader(
        TensorDataset(images, labels),
        batch_size=4,
    )

    model_cfg = ModelConfig(num_classes=len(classes), pretrained=False, image_size=64)
    train_cfg = TrainConfig(
        epochs=2,
        batch_size=4,
        grad_accum_steps=1,
        mixed_precision=False,
        output_dir=tmp_path,
        checkpoint_name="best_test.pt",
    )
    ctx = TrainingContext(
        cfg=train_cfg,
        model_cfg=model_cfg,
        options=TrainOptions(use_mixup=False, use_ema=True, freeze_epochs=1),
        device=torch.device("cpu"),
        train_loader=loader,
        val_loader=loader,
        classes=classes,
        tracker=NullTracker(),
    )
    best_acc = run_training(ctx)
    assert 0.0 <= best_acc <= 1.0
    assert (tmp_path / "best_test.pt").exists()

    model = build_model(model_cfg.model_name, num_classes=len(classes), pretrained=False)
    criterion = torch.nn.CrossEntropyLoss()
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3)
    loss, acc, step = train_one_epoch(
        model,
        loader,
        criterion,
        opt,
        scaler=None,
        device=torch.device("cpu"),
        accum_steps=1,
        use_mixup=False,
    )
    val_loss, val_acc = evaluate(model, loader, criterion, torch.device("cpu"))
    assert loss >= 0.0 and val_loss >= 0.0
    assert 0.0 <= acc <= 1.0 and 0.0 <= val_acc <= 1.0
    assert step == 0
```

---

## `tests/test_smoke.py`

Size: 115 bytes

```python
from __future__ import annotations


def test_src_importable() -> None:
    import src

    assert src is not None
```

---

## `tests/test_split.py`

Size: 1,050 bytes

```python
from __future__ import annotations

import importlib
from pathlib import Path

import pytest


def test_split_class_ratios(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    split_mod = importlib.import_module("src.data.06_split")
    raw_dir = tmp_path / "raw"
    processed_dir = tmp_path / "processed"
    class_dir = raw_dir / "baklava"
    class_dir.mkdir(parents=True)

    for idx in range(20):
        (class_dir / f"{idx:06d}.jpg").write_bytes(b"img")

    monkeypatch.setattr(split_mod, "RAW_DIR", raw_dir)
    monkeypatch.setattr(split_mod, "PROCESSED_DIR", processed_dir)

    stats = split_mod.split_class(class_dir)
    assert stats == {"total": 20, "train": 5, "val": 5, "test": 10}

    split_files = {
        split: {p.name for p in (processed_dir / split / "baklava").iterdir()}
        for split in ("train", "val", "test")
    }
    assert len(split_files["train"] & split_files["val"]) == 0
    assert len(split_files["train"] & split_files["test"]) == 0
    assert len(split_files["val"] & split_files["test"]) == 0
```

---

## `docs/30_Foods_List.pdf`

Size: 163,278 bytes

_(Content was not included by reta export)_

---

## `docs/MLOps From Code to Production.pdf`

Size: 5,351,374 bytes

_(Content was not included by reta export)_

---

## `docs/MLOps_and_AI_Systems_Project_Pipeline.pdf`

Size: 205,294 bytes

_(Content was not included by reta export)_

---

## `Makefile.bak`

Size: 2,545 bytes

_(Content was not included by reta export)_

---

## `poetry.lock`

Size: 889,963 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/02_filter_broken.cpython-312.pyc`

Size: 8,401 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/03_deduplicate.cpython-312.pyc`

Size: 3,855 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/04_trim.cpython-312.pyc`

Size: 3,721 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/06_split.cpython-312.pyc`

Size: 4,115 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/07_renumber.cpython-312.pyc`

Size: 5,953 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/10_status.cpython-312.pyc`

Size: 7,632 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/__init__.cpython-312.pyc`

Size: 156 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/__init__.cpython-312.pyc`

Size: 158 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/config.cpython-312.pyc`

Size: 4,029 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/dataset.cpython-312.pyc`

Size: 5,806 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/engine.cpython-312.pyc`

Size: 11,219 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/model.cpython-312.pyc`

Size: 7,033 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/trainer.cpython-312.pyc`

Size: 22,115 bytes

_(Content was not included by reta export)_

---

## `data/`

Size: 3,760,820,478 bytes

_(Directory content was not included by reta export)_

---

## `exports/`

Size: 177,035 bytes

_(Directory content was not included by reta export)_

---

## `mlruns/`

Size: 0 bytes

_(Directory content was not included by reta export)_

---

## `models/`

Size: 99,114,764 bytes

_(Directory content was not included by reta export)_

---

## `monitoring/data/`

Size: 0 bytes

_(Directory content was not included by reta export)_

---

## `notebooks/`

Size: 0 bytes

_(Directory content was not included by reta export)_

---
