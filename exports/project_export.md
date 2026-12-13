# Project Export — MLOps_Project

**Root:** `/home/eray/Masaüstü/MLOps_Project`

**Files:** 62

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
- `debug_train.py`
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
- `src/api/main.py`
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
- `src/utils.py`
- `tests/.gitkeep`
- `tests/__init__.py`
- `tests/test_api.py`
- `tests/test_smoke.py`
- `tests/test_split.py`
- `docs/30_Foods_List.pdf` (159.5 KB, content omitted)
- `docs/MLOps From Code to Production.pdf` (5.1 MB, content omitted)
- `docs/MLOps_and_AI_Systems_Project_Pipeline.pdf` (200.5 KB, content omitted)
- `Makefile.bak` (14.6 KB, content omitted)
- `poetry.lock` (869.1 KB, content omitted)
- `src/data/__pycache__/02_filter_broken.cpython-312.pyc` (8.3 KB, content omitted)
- `src/data/__pycache__/03_deduplicate.cpython-312.pyc` (3.9 KB, content omitted)
- `src/data/__pycache__/04_trim.cpython-312.pyc` (3.7 KB, content omitted)
- `src/data/__pycache__/06_split.cpython-312.pyc` (4.1 KB, content omitted)
- `src/data/__pycache__/07_renumber.cpython-312.pyc` (6.1 KB, content omitted)
- `src/data/__pycache__/10_status.cpython-312.pyc` (7.5 KB, content omitted)
- `src/data/__pycache__/__init__.cpython-312.pyc` (156.0 B, content omitted)
- `src/models/__pycache__/__init__.cpython-312.pyc` (158.0 B, content omitted)
- `src/models/__pycache__/config.cpython-312.pyc` (3.6 KB, content omitted)
- `src/models/__pycache__/dataset.cpython-312.pyc` (4.3 KB, content omitted)
- `src/models/__pycache__/model.cpython-312.pyc` (1.6 KB, content omitted)
- `data/` (2.4 GB, content omitted)
- `exports/` (148.9 KB, content omitted)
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

Size: 127 bytes

```bash
# MLflow
MLFLOW_TRACKING_URI=file:///app/mlruns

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

Size: 1,101 bytes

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

# Kisisel kontrol scripti
check_project.sh
export.py
Makefile

# Suspicious data
data/suspicious/
data/reports/

# Buyuk veri arsivleri
data/*.zip
data/*.tar.gz
data/*.7z

# PDF'ler (ders materyali)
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

## `debug_train.py`

Size: 1,464 bytes

```python
import torch
from torch.utils.data import DataLoader

from src.models.config import CLASS_TO_IDX, PROCESSED_DIR
from src.models.dataset import FoodDataset, get_eval_transforms
from src.models.model import build_model

model = build_model(pretrained=True, num_classes=30)

# Hangi head?
print("Head type:", type(model.get_classifier()).__name__)
print("Head params:", sum(p.numel() for p in model.get_classifier().parameters()))

# Backbone frozen, head trainable
for p in model.parameters():
    p.requires_grad = False
for p in model.get_classifier().parameters():
    p.requires_grad = True

print("Trainable params:", sum(p.numel() for p in model.parameters() if p.requires_grad))

# Data (aug YOK — saf öğrenme testi)
ds = FoodDataset(PROCESSED_DIR, "train", CLASS_TO_IDX, get_eval_transforms())
loader = DataLoader(ds, batch_size=16, shuffle=True, num_workers=2)
print("Train size:", len(ds))

# Kısa head-only training, lr=1e-3 (yüksek)
opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-3)
crit = torch.nn.CrossEntropyLoss()
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model.to(device).train()

for step, (imgs, lbls) in enumerate(loader):
    imgs, lbls = imgs.to(device), lbls.to(device)
    opt.zero_grad()
    loss = crit(model(imgs), lbls)
    loss.backward()
    opt.step()
    if step % 20 == 0:
        print(f"step {step:3d}  loss={loss.item():.3f}")
    if step >= 100:
        break
```

---

## `docker/.gitkeep`

Size: 0 bytes

_(empty file)_

```

```

---

## `docker/docker-compose.yml`

Size: 3,211 bytes

```yaml
services:
  # ============================================================
  # MLOPS STACK - PDF sayfa 5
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
        pip install --no-cache-dir psycopg2-binary boto3 &&
        exec mlflow server \
          --backend-store-uri postgresql://mlflow:mlflow@postgres:5432/mlflow \
          --default-artifact-root s3://mlflow/ \
          --host 0.0.0.0 \
          --port 5000
    depends_on:
      - postgres
      - minio
    restart: unless-stopped

  minio:
    image: cgr.dev/chainguard/minio:latest
    container_name: chefai-minio
    user: "0:0"
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      - MINIO_ROOT_USER=minioadmin
      - MINIO_ROOT_PASSWORD=minioadmin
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
      - "5432:5432"
    environment:
      - POSTGRES_USER=mlflow
      - POSTGRES_PASSWORD=mlflow
      - POSTGRES_DB=mlflow
    volumes:
      - postgres-data:/var/lib/postgresql/data
    restart: unless-stopped

  # ============================================================
  # API + MONITORING (profil ile ayrildi; setup'ta kalkmaz)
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

Size: 1,420 bytes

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

COPY src/ ./src/
COPY README.md ./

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

## ADIM 4: Duplicate (Ayni) Gorselleri Sil

Script : `src/data/03_deduplicate.py`
Amac   : MD5 piksel hash karsilastirmasi ile birebir ayni gorselleri siler.

    poetry run python -m src.data.03_deduplicate

---

## ADIM 5: Fazlaliklari Extradata'ya Tasi

Script : `src/data/04_trim.py`
Amac   : Her sinifta 200'den fazla gorsel varsa, fazlasini `data/extradata/` altina tasir.

    poetry run python -m src.data.04_trim

Geri almak icin:

    poetry run python -m src.data.11_manage restore extra

---

## ADIM 6: Yeniden Numaralandirma ve Durum Kontrolu

Script : `src/data/07_renumber.py`, `src/data/10_status.py`
Amac   : `data/raw/` gorsellerini 000001.. formatina cevirir ve guncel durumu raporlar.

    poetry run python -m src.data.07_renumber --raw-only
    poetry run python -m src.data.10_status

---

## ADIM 7: Train / Val / Test Bolumu

Script : `src/data/06_split.py`
Amac   : `data/raw/` icindeki gorselleri %25/%25/%50 oraninda `data/processed/{train,val,test}/<sinif>/` altina kopyalar.

    poetry run python -m src.data.06_split

Beklenen (30 sinif x 200 gorsel):
- train : 1500
- val   : 1500
- test  : 3000
- TOPLAM: 6000

---

## ADIM 8: DVC ile Versiyonlama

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
| 05 | `04_trim.py`             | Fazlaliklari tasi           | `data/extradata/`  |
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

Size: 349 bytes

```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  # Prometheus kendini izlesin
  - job_name: "prometheus"
    static_configs:
      - targets: ["localhost:9090"]

  # ChefAI API (deploy asamasinda aktif olacak)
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

Size: 8,085 bytes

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
├── export.py             Source code exporter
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
| `22` | `22_explain.py` | Generate GradCAM attribution heatmaps (`shap_heatmap.png`) |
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

## Export

Export all text-based project source files into a single file:

```bash
poetry run python export.py -o project_export.txt
```

## Authors

Eray, Burak

## License

MIT License (see [LICENSE](LICENSE))
````

---

## `scripts/best_acc.py`

Size: 1,876 bytes

```python
"""
En iyi dogruluk oranlarini gosterir:
  1. Local checkpoint (models/best_model.pt)
  2. MLflow top runs

Kullanim:
    poetry run python scripts/best_acc.py
    veya
    make best-acc
"""

from __future__ import annotations

from pathlib import Path

CHECKPOINT = Path("models/best_model.pt")

print("=== Local checkpoint (models/best_model.pt) ===")
if CHECKPOINT.exists():
    try:
        import torch

        ckpt = torch.load(CHECKPOINT, map_location="cpu", weights_only=False)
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
    print("  NOT FOUND (henuz egitim yapilmamis)")

print()
print("=== MLflow top 5 runs ===")
try:
    from mlflow.tracking import MlflowClient

    client = MlflowClient("http://localhost:5000")
    exp = client.get_experiment_by_name("chefai-food-classification")
    if exp is None:
        print("  (experiment bulunamadi - henuz egitim yok)")
    else:
        runs = client.search_runs(
            [exp.experiment_id],
            order_by=["metrics.best_val_acc DESC"],
            max_results=5,
        )
        if not runs:
            print("  (run bulunamadi)")
        else:
            for i, r in enumerate(runs, 1):
                acc = r.data.metrics.get("best_val_acc", 0)
                status = r.info.status
                rid = r.info.run_id[:8]
                print(f"  {i}. {rid} | best_val_acc={acc * 100:.2f}% | {status}")
except Exception:
    print("  MLflow erisilemedi (make docker-up calistir)")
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

Size: 2,667 bytes

```python
"""Best model metadata'sini JSON olarak kaydeder."""

import hashlib
import json
from datetime import datetime
from pathlib import Path

import torch

CKPT = Path("models/champion_08717.pt")
OUT = Path("models/champion_08717_meta.json")

ckpt = torch.load(CKPT, map_location="cpu", weights_only=False)
sha = hashlib.sha256(CKPT.read_bytes()).hexdigest()[:16]

meta = {
    "checkpoint_file": str(CKPT),
    "checkpoint_size_mb": round(CKPT.stat().st_size / 1024 / 1024, 2),
    "checkpoint_sha256_16": sha,
    "saved_at": datetime.now().isoformat(),
    "training": {
        "run_name": "painted-swan-832",
        "run_id": "a1fb96e8d9da4d95bfe8165636ba6dbb",
        "mlflow_url": "http://localhost:5000/#/experiments/1/runs/a1fb96e8d9da4d95bfe8165636ba6dbb",
        "best_epoch": int(ckpt["epoch"]) + 1,
        "best_val_acc": float(ckpt["val_acc"]),
        "num_classes": int(ckpt["num_classes"]),
        "total_epochs": 35,
        "early_stopping": "not triggered",
        "hyperparams": {
            "model": "tf_efficientnetv2_b0.in1k",
            "batch_size": 8,
            "grad_accum_steps": 4,
            "learning_rate": 1e-3,
            "weight_decay": 1e-5,
            "freeze_epochs": 3,
            "backbone_lr_after_unfreeze": 1e-4,
            "head_lr_after_unfreeze": 1e-3,
            "bn_frozen": 59,
            "mixed_precision": True,
            "label_smoothing": 0.1,
            "mixup": True,
            "ema": True,
            "scheduler": "CosineAnnealingLR T_max=35",
            "patience": 12,
            "seed": 42,
        },
        "data": {
            "train_samples": 4800,
            "val_samples": 600,
            "test_samples": 600,
            "classes": 30,
            "split_ratio": "80/10/10",
        },
    },
    "evaluation": {
        "val_acc": 0.8717,
        "test_acc": 0.8650,
        "macro_f1": 0.86,
        "weighted_f1": 0.86,
        "tta_views": 4,
        "confusion_matrix": "models/confusion_matrix.png",
    },
    "weak_classes": {
        "tavuk_sote": {"recall": 0.60, "confused_with": "izgara_tavuk"},
        "imam_bayildi": {"recall": 0.60, "confused_with": "karniyarik"},
        "pide": {"recall": 0.65, "confused_with": "pizza"},
        "mercimek_corbasi": {"recall": 0.75, "confused_with": "ezogelin_corbasi"},
    },
    "known_issues": [
        "MLflow artifact upload failed (S3 credentials) - metrics saved, model file local only",
        "MLflow log_model bug: final epoch model logged, not best epoch",
    ],
}

OUT.write_text(json.dumps(meta, indent=2, ensure_ascii=False))
print(f"Yazildi: {OUT}")
print(json.dumps(meta, indent=2, ensure_ascii=False))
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

## `src/api/main.py`

Size: 7,496 bytes

```python
"""ChefAI - FastAPI serving (predict + allergy check + Prometheus)."""

from __future__ import annotations

import asyncio
import io
import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any

import torch
from fastapi import FastAPI, File, HTTPException, UploadFile
from PIL import Image
from prometheus_fastapi_instrumentator import Instrumentator
from pydantic import BaseModel

from src.models.config import IDX_TO_CLASS, ModelConfig
from src.models.dataset import get_eval_transforms
from src.models.model import build_model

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

MAX_UPLOAD_BYTES = 10 * 1024 * 1024

MODEL: torch.nn.Module | None = None
MODEL_PATH = os.getenv("MODEL_PATH", "models/best_model.pt")
CFG = ModelConfig()
IMAGE_SIZE = CFG.image_size
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
TRANSFORM = get_eval_transforms(IMAGE_SIZE)
IDX_TO_CLASS_ACTIVE: dict[int, str] = dict(IDX_TO_CLASS)


@asynccontextmanager
async def lifespan(app: FastAPI):
    global MODEL, IDX_TO_CLASS_ACTIVE
    cfg = ModelConfig()
    path = Path(MODEL_PATH)
    ckpt: dict[str, Any] | None = None
    num_classes = cfg.num_classes

    if path.exists():
        ckpt = torch.load(path, map_location=DEVICE, weights_only=False)
        ckpt_classes = ckpt.get("classes")
        if isinstance(ckpt_classes, list) and ckpt_classes:
            IDX_TO_CLASS_ACTIVE = dict(enumerate(ckpt_classes))
            num_classes = len(ckpt_classes)
        else:
            IDX_TO_CLASS_ACTIVE = dict(IDX_TO_CLASS)
            num_classes = int(ckpt.get("num_classes", cfg.num_classes))

    model = build_model(
        model_name=cfg.model_name,
        num_classes=num_classes,
        pretrained=False,
        dropout=cfg.dropout,
    )
    if ckpt is not None:
        model.load_state_dict(ckpt["model_state"])
        print(f"[chefai-api] Model loaded: {path} (val_acc={ckpt.get('val_acc', '?')})")
    else:
        print(f"[chefai-api] WARNING: {path} missing, using random weights")
    MODEL = model.to(DEVICE).eval()
    yield
    MODEL = None


app = FastAPI(title="ChefAI", version="1.0.0", lifespan=lifespan)
Instrumentator().instrument(app).expose(app)


# -------------------------------------------------------------------
# Schemas
# -------------------------------------------------------------------
class Prediction(BaseModel):
    class_name: str
    confidence: float
    top5: list[dict]


class AllergyCheck(BaseModel):
    class_name: str
    confidence: float
    allergens: list[str]
    warnings: list[str]
    safe: bool


# -------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------
async def _load_image(file: UploadFile) -> Image.Image:
    if file.content_type and not file.content_type.startswith("image/"):
        raise HTTPException(400, "Gecersiz dosya turu (image/* bekleniyor)")
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if not data:
        raise HTTPException(400, "Bos dosya")
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "Dosya boyutu cok buyuk (maksimum 10 MB)")
    try:
        return Image.open(io.BytesIO(data)).convert("RGB")
    except Exception as e:
        raise HTTPException(400, f"Gorsel acilamadi: {e}") from e


@torch.no_grad()
def _predict(img: Image.Image) -> Prediction:
    if MODEL is None:
        raise HTTPException(503, "Model yuklu degil")

    if not isinstance(img, Image.Image):
        raise HTTPException(
            400,
            f"Beklenen PIL Image, alinan: {type(img).__name__}",
        )

    transformed = TRANSFORM(img)
    if not isinstance(transformed, torch.Tensor):
        raise HTTPException(
            500,
            f"TRANSFORM tensor dondurmedi: {type(transformed).__name__}",
        )
    if transformed.dim() != 3:
        raise HTTPException(
            500,
            f"Beklenen (C,H,W), alinan: {tuple(transformed.shape)}",
        )

    tensor = transformed.unsqueeze(0).to(DEVICE)
    probs = MODEL(tensor).softmax(dim=1)[0]
    top_k = min(5, int(probs.numel()))
    top5_probs, top5_idx = probs.topk(top_k)
    top5: list[dict[str, Any]] = [
        {"class_name": IDX_TO_CLASS_ACTIVE[int(i)], "confidence": float(p)}
        for p, i in zip(top5_probs, top5_idx, strict=False)
    ]
    best_class = IDX_TO_CLASS_ACTIVE[int(top5_idx[0])]
    best_conf = float(top5_probs[0])
    return Prediction(class_name=best_class, confidence=best_conf, top5=top5)


# -------------------------------------------------------------------
# Endpoints
# -------------------------------------------------------------------
@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model_loaded": MODEL is not None,
        "device": str(DEVICE),
        "model_path": MODEL_PATH,
    }


@app.post("/predict", response_model=Prediction)
async def predict(file: UploadFile = File(...)):
    img = await _load_image(file)
    # CPU/GPU-bound islemi event loop'u bloklamadan thread'e devret
    return await asyncio.to_thread(_predict, img)


def _normalize_allergen_key(key: str) -> str:
    tr_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return key.translate(tr_map).strip().lower()


@app.post("/check-allergy", response_model=AllergyCheck)
async def check_allergy(file: UploadFile = File(...), allergens: str = ""):
    """allergens: 'gluten,sut' gibi virgulle ayrilmis liste"""
    img = await _load_image(file)
    pred = await asyncio.to_thread(_predict, img)
    user_allergens = [a.strip() for a in allergens.split(",") if a.strip()]

    warnings: list[str] = []
    for raw_a in user_allergens:
        norm_a = _normalize_allergen_key(raw_a)
        if norm_a not in ALLERGENS:
            warnings.append(f"Alerjen '{raw_a}' izlenen alerjenler listesinde bulunmuyor")
        elif pred.class_name in ALLERGENS[norm_a]:
            warnings.append(f"'{pred.class_name}' {raw_a} icerebilir")

    return AllergyCheck(
        class_name=pred.class_name,
        confidence=pred.confidence,
        allergens=user_allergens,
        warnings=warnings,
        safe=len(warnings) == 0,
    )
```

---

## `src/data/01_download.py`

Size: 26,788 bytes

```python
"""Download class images up to the target count using icrawler engines.

Usage:
    poetry run python -m src.data.01_download
"""

from __future__ import annotations

import time
from pathlib import Path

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

# Tarih filtreleri: Google icin farkli yillar kullanilir (daha cesitli sonuclar)
# (baslangic_yil, baslangic_ay, baslangic_gun), (bitis_yil, bitis_ay, bitis_gun)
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
    # Flickr icrawler API key ister; FLICKR_API_KEY env yoksa sessizce 0 indirir.
    # .env'e FLICKR_API_KEY ekledikten sonra True yap.
    "flickr": False,
}

# -------------------------------------------------------------------
# SELECTED CLASSES / SECILEN SINIFLAR
# Bos birakilirsa TUM 30 sinif taranir.
# -------------------------------------------------------------------
SELECTED: list[str] = []  # bos = hepsi

# -------------------------------------------------------------------
# FOOD LIST / YEMEK LISTESI
# Her yemek icin coklu dil ve coklu aci kullanilir.
# -------------------------------------------------------------------
FOODS = {
    # =================================================================
    # CORBALAR
    # =================================================================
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
    # =================================================================
    # ANA YEMEK - ET VE TAVUK
    # =================================================================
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
    # =================================================================
    # ANA YEMEK - SEBZE
    # =================================================================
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
    # =================================================================
    # HAMUR ISLERI
    # =================================================================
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
    # =================================================================
    # PILAV VE MAKARNA
    # =================================================================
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
    # =================================================================
    # KAHVALTILIK
    # =================================================================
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
    # =================================================================
    # TATLILAR
    # =================================================================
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
    """Klasordeki en buyuk sayisal dosya adi (ornek: 00123.jpg -> 123)."""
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
    """
    Offset'e gore tarih filtresi secer (dongu halinde).
    Boylece ayni terim farkli yillarda aranir -> farkli sonuclar.
    """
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


def download_bing(folder: Path, query: str, count: int, offset: int, date_filter=None):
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


def download_baidu(folder: Path, query: str, count: int, offset: int, date_filter=None):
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


def download_flickr(folder: Path, query: str, count: int, offset: int, date_filter=None):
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


ENGINE_FUNCTIONS = {
    "google": download_google,
    "bing": download_bing,
    "baidu": download_baidu,
    "flickr": download_flickr,
}


# -------------------------------------------------------------------
# DOWNLOAD UNTIL TARGET
# -------------------------------------------------------------------
def download_until_target(folder: Path, queries: list, target: int, offset: int):
    """
    Her turda mevcut sayiyi kontrol eder.
    Hedefe ulasirsa hemen durur, bir sonraki sinifa gecer.
    """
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

            # Google icin tarih filtresi kullan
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
    print(f"Selected classes: {len(SELECTED) if SELECTED else 'ALL (30)'}")
    print(f"Target/class : {TARGET_COUNT}")
    print()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    target_list = SELECTED if SELECTED else list(FOODS.keys())

    print(f"{'Class':<25} {'Current':>8} {'Target':>8} {'Status':>10}")
    print("-" * 60)

    plan = []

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
        plan.append((class_name, current))

    print("-" * 60)
    print(f"Classes to download: {len(plan)}")

    if not plan:
        print("All classes at target.")
        return

    answer = input("\nStart downloading? (y/n): ").strip().lower()
    if answer != "y":
        print("Cancelled.")
        return

    for class_name, start_count in plan:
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

Size: 5,537 bytes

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

from PIL import Image, ImageOps
from tqdm import tqdm

from src.utils import RAW_DIR, REPORT_DIR, list_images

warnings.filterwarnings("ignore", category=UserWarning, module="PIL")
warnings.filterwarnings("ignore", category=UserWarning, module="PIL.TiffImagePlugin")

MIN_SIZE = 200
DEFAULT_WORKERS = 4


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
                transposed = ImageOps.exif_transpose(img)
                if transposed is not None:
                    w, h = transposed.size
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

    classes = sorted(p for p in RAW_DIR.iterdir() if p.is_dir())
    print(f"Classes: {len(classes)}")
    print(f"Mode   : {'DRY RUN' if args.dry_run else 'DELETE'} | Quick: {args.quick}\n")

    grand_total = {"total": 0, "ok": 0, "small": 0, "broken": 0, "missing": 0}
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        for class_dir in classes:
            s = process_class(class_dir, args.dry_run, args.quick, executor, csv_writer)
            for k in grand_total:
                grand_total[k] += s[k]
            print(
                f"  {class_dir.name:<25} total={s['total']:>4} ok={s['ok']:>4} "
                f"small={s['small']:>3} broken={s['broken']:>3} missing={s['missing']:>2}"
            )

    moved = grand_total["small"] + grand_total["broken"] + grand_total["missing"]
    print("\n" + "=" * 60)
    print(f"Total: {grand_total['total']} | OK: {grand_total['ok']} | Flagged: {moved}")

    if csv_file is not None:
        csv_file.close()
        print(f"CSV report: {csv_path}")


if __name__ == "__main__":
    main()
```

---

## `src/data/03_deduplicate.py`

Size: 2,339 bytes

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

from src.utils import RAW_DIR, list_images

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
                digest = hashlib.md5(img.convert("RGB").tobytes()).hexdigest()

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

    classes = sorted(p for p in RAW_DIR.iterdir() if p.is_dir())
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

Size: 2,292 bytes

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

from src.utils import EXTRA_DIR, RAW_DIR, list_images, safe_move

DEFAULT_TARGET = 200
SEED = 42


def trim_class(class_dir: Path, target_count: int, dry_run: bool) -> dict[str, int]:
    """Keep target_count images in class_dir and move excess to extradata/."""
    images = list_images(class_dir)
    stats = {"before": len(images), "after": len(images), "moved": 0}
    if len(images) <= target_count:
        return stats

    rng = random.Random(SEED)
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

    if not RAW_DIR.exists():
        print(f"ERROR: {RAW_DIR} does not exist.")
        return

    classes = sorted(p for p in RAW_DIR.iterdir() if p.is_dir())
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

Size: 2,489 bytes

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

from src.utils import PROCESSED_DIR, RAW_DIR, list_images, safe_copy

TRAIN_RATIO = 0.25
VAL_RATIO = 0.25
TEST_RATIO = 0.50
SEED = 42


def split_class(class_dir: Path) -> dict[str, int]:
    """Deterministically copy class images into train, val, and test splits."""
    images = list_images(class_dir)
    rng = random.Random(SEED)
    rng.shuffle(images)

    n = len(images)
    n_train = int(n * TRAIN_RATIO)
    n_val = int(n * VAL_RATIO)

    splits = {
        "train": images[:n_train],
        "val": images[n_train : n_train + n_val],
        "test": images[n_train + n_val :],
    }

    for split_name, split_imgs in splits.items():
        dst_dir = PROCESSED_DIR / split_name / class_dir.name
        for img in split_imgs:
            safe_copy(img, dst_dir)

    return {
        "total": n,
        "train": len(splits["train"]),
        "val": len(splits["val"]),
        "test": len(splits["test"]),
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
    classes = sorted(p for p in RAW_DIR.iterdir() if p.is_dir())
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

Size: 3,908 bytes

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
from pathlib import Path

from src.utils import PROCESSED_DIR, RAW_DIR, count_images, list_images

ALL_SPLITS = ["train", "val", "test"]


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

    temp_paths: list[Path] = []
    for i, img in enumerate(images, 1):
        temp_path = class_dir / f"_tmp_{i:0{pad}d}{img.suffix.lower()}"
        if not dry_run:
            try:
                img.rename(temp_path)
            except Exception as e:
                print(f"  RENAME ERROR: {img.name}: {e}")
                continue
        temp_paths.append(temp_path)

    renamed = 0
    for i, temp in enumerate(temp_paths, 1):
        final_path = class_dir / f"{prefix}{i:0{pad}d}{temp.suffix.lower()}"
        if not dry_run:
            try:
                temp.rename(final_path)
                renamed += 1
            except Exception as e:
                print(f"  RENAME ERROR: {temp.name}: {e}")
        else:
            renamed += 1

    return renamed


def renumber_dir(base_dir: Path, dry_run: bool) -> int:
    """Renumber every class directory inside base_dir."""
    if not base_dir.exists():
        print(f"  ({base_dir.name}/ missing, skipped)")
        return 0

    classes = sorted(p for p in base_dir.iterdir() if p.is_dir())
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
        invalid = [s for s in splits if s not in ALL_SPLITS]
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

Size: 3,876 bytes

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
    count_images,
    folder_size_bytes,
    human_mb,
)


def report_raw() -> tuple[int, int]:
    """Report per-class image counts and sizes in data/raw/."""
    print("=" * 70)
    print("RAW STATUS (data/raw/)")
    print("=" * 70)
    if not RAW_DIR.exists():
        print(f"  {RAW_DIR} missing!")
        return 0, 0

    classes = sorted(p for p in RAW_DIR.iterdir() if p.is_dir())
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
    for split in ["train", "val", "test"]:
        split_dir = PROCESSED_DIR / split
        if not split_dir.exists():
            print(f"{split:<10} {'-':>7} {'0':>8} {'-':>12}")
            continue
        classes = sorted(p for p in split_dir.iterdir() if p.is_dir())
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
        classes = sorted(p for p in path.iterdir() if p.is_dir())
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

Size: 6,390 bytes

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
    count_images,
    folder_size_bytes,
    human_mb,
    list_images,
    safe_copy,
    safe_move,
)

ALL_SPLITS = ["train", "val", "test"]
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

    class_dirs = sorted(p for p in source_dir.iterdir() if p.is_dir())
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

    classes = sorted(p for p in BROKEN_DIR.iterdir() if p.is_dir())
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
        for split in ALL_SPLITS:
            split_dir = PROCESSED_DIR / split
            if not split_dir.exists():
                continue
            for class_dir in sorted(p for p in split_dir.iterdir() if p.is_dir()):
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
    for split in ALL_SPLITS:
        sd = PROCESSED_DIR / split
        if sd.exists():
            n = sum(count_images(c) for c in sd.iterdir() if c.is_dir())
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

Size: 12,882 bytes

```python
"""ChefAI model training script with MLflow tracking, AMP, EMA, and SWA.

Usage:
    poetry run python -m src.models.20_train --epochs 50 --batch-size 8
"""

from __future__ import annotations

import argparse
import time
import warnings

import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn
from torch.amp import GradScaler
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR, LinearLR, LRScheduler, SequentialLR
from torch.optim.swa_utils import AveragedModel, update_bn
from torch.utils.data import DataLoader

from src.models.config import CLASS_TO_IDX, CLASSES, ModelConfig, TrainConfig
from src.models.dataset import FoodDataset, get_eval_transforms, get_train_transforms
from src.models.engine import evaluate, set_seed, train_one_epoch
from src.models.model import build_model


def main() -> None:
    warnings.filterwarnings(
        "ignore",
        message=r".*epoch parameter.*scheduler\.step.*",
        category=UserWarning,
    )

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
    args = parser.parse_args()

    cfg = TrainConfig()
    model_cfg = ModelConfig()
    if args.epochs:
        cfg.epochs = args.epochs
    if args.batch_size:
        cfg.batch_size = args.batch_size
    if args.lr:
        cfg.learning_rate = args.lr

    use_mixup = not args.no_mixup
    use_ema = not args.no_ema

    set_seed(cfg.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")
    if device.type == "cuda":
        print(f"GPU   : {torch.cuda.get_device_name(0)}")
        print(f"VRAM  : {torch.cuda.get_device_properties(0).total_memory / 1024**3:.2f} GB")
    print(f"Model : {model_cfg.model_name}")
    print(f"MixUp : {'ON' if use_mixup else 'OFF'} | EMA: {'ON' if use_ema else 'OFF'}")

    train_ds = FoodDataset(cfg.data_dir, "train", CLASS_TO_IDX, get_train_transforms())
    val_ds = FoodDataset(cfg.data_dir, "val", CLASS_TO_IDX, get_eval_transforms())

    persistent = cfg.num_workers > 0
    prefetch = 2 if cfg.num_workers > 0 else None
    train_loader = DataLoader(
        train_ds,
        batch_size=cfg.batch_size,
        shuffle=True,
        drop_last=True,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
        persistent_workers=persistent,
        prefetch_factor=prefetch,
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=cfg.batch_size,
        shuffle=False,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
        persistent_workers=persistent,
        prefetch_factor=prefetch,
    )
    print(f"Train: {len(train_ds)} | Val: {len(val_ds)} | workers={cfg.num_workers}")

    model = build_model(
        model_name=model_cfg.model_name,
        num_classes=model_cfg.num_classes,
        pretrained=model_cfg.pretrained,
        dropout=model_cfg.dropout,
    ).to(device)

    ema_model: nn.Module | None = None
    if use_ema:
        ema_model = build_model(
            model_name=model_cfg.model_name,
            num_classes=model_cfg.num_classes,
            pretrained=False,
            dropout=model_cfg.dropout,
        ).to(device)
        ema_model.load_state_dict(model.state_dict())
        for p in ema_model.parameters():
            p.requires_grad = False

    criterion = nn.CrossEntropyLoss(label_smoothing=0.1)
    optimizer = AdamW(model.parameters(), lr=cfg.learning_rate, weight_decay=cfg.weight_decay)
    scaler = GradScaler(device.type) if cfg.mixed_precision and device.type == "cuda" else None

    freeze_epochs = int(args.freeze_epochs)
    if freeze_epochs > 0:
        try:
            head = model.get_classifier()  # type: ignore[operator]
            head_param_ids = {id(p) for p in head.parameters()}
        except AttributeError:
            prefixes = ("classifier", "head", "fc")
            head_param_ids = {id(p) for n, p in model.named_parameters() if n.startswith(prefixes)}

        frozen = trainable = 0
        for _, p in model.named_parameters():
            if id(p) in head_param_ids:
                p.requires_grad = True
                trainable += 1
            else:
                p.requires_grad = False
                frozen += 1
        print(f"Backbone frozen: {frozen} params, {trainable} head params ({freeze_epochs} epochs)")

    scheduler: LRScheduler
    if freeze_epochs > 0:
        scheduler = CosineAnnealingLR(optimizer, T_max=max(cfg.epochs, 1))
        print(f"LR schedule: Cosine (T_max={cfg.epochs})")
    else:
        warmup_epochs = max(1, min(2, cfg.epochs // 10))
        warmup_sched = LinearLR(optimizer, start_factor=0.5, total_iters=warmup_epochs)
        cosine_sched = CosineAnnealingLR(optimizer, T_max=max(cfg.epochs - warmup_epochs, 1))
        scheduler = SequentialLR(
            optimizer,
            schedulers=[warmup_sched, cosine_sched],
            milestones=[warmup_epochs],
        )
        print(f"LR schedule: Warmup({warmup_epochs}) + Cosine")

    if not args.no_mlflow:
        mlflow.set_tracking_uri(cfg.mlflow_tracking_uri)
        mlflow.set_experiment(cfg.mlflow_experiment)
        mlflow.start_run(run_name=cfg.mlflow_run_name or None)
        mlflow.log_params(
            {
                "epochs": cfg.epochs,
                "batch_size": cfg.batch_size,
                "grad_accum_steps": cfg.grad_accum_steps,
                "learning_rate": cfg.learning_rate,
                "weight_decay": cfg.weight_decay,
                "model": model_cfg.model_name,
                "mixed_precision": cfg.mixed_precision,
                "num_classes": model_cfg.num_classes,
                "label_smoothing": 0.1,
                "mixup": use_mixup,
                "ema": use_ema,
                "freeze_epochs": freeze_epochs,
            }
        )

    best_val_acc = 0.0
    best_train_acc = 0.0
    patience_counter = 0
    global_step = 0
    cfg.output_dir.mkdir(parents=True, exist_ok=True)
    best_path = cfg.output_dir / cfg.checkpoint_name

    swa_start = cfg.epochs - 10
    swa_model: AveragedModel | None = None

    for epoch in range(cfg.epochs):
        if freeze_epochs > 0 and epoch == freeze_epochs:
            for p in model.parameters():
                p.requires_grad = True
            try:
                head_params = list(model.get_classifier().parameters())  # type: ignore[operator]
                head_ids = {id(p) for p in head_params}
            except AttributeError:
                head_params = [p for n, p in model.named_parameters() if n.startswith("classifier")]
                head_ids = {id(p) for p in head_params}
            backbone_params = [p for p in model.parameters() if id(p) not in head_ids]

            optimizer = AdamW(
                [
                    {"params": backbone_params, "lr": cfg.learning_rate * 0.1},
                    {"params": head_params, "lr": cfg.learning_rate},
                ],
                weight_decay=cfg.weight_decay,
            )
            scheduler = CosineAnnealingLR(optimizer, T_max=max(cfg.epochs - epoch, 1))

            bn_frozen = 0
            for module in model.modules():
                if isinstance(module, nn.BatchNorm1d | nn.BatchNorm2d):
                    module.eval()
                    module.momentum = 0.0
                    bn_frozen += 1
            print(
                f"Backbone unfrozen (epoch {epoch + 1}): "
                f"backbone_lr={cfg.learning_rate * 0.1:.1e}, "
                f"head_lr={cfg.learning_rate:.1e}, bn_frozen={bn_frozen}"
            )

        t0 = time.time()
        train_loss, train_acc, global_step = train_one_epoch(
            model,
            train_loader,
            criterion,
            optimizer,
            scaler,
            device,
            cfg.grad_accum_steps,
            use_mixup=use_mixup,
            ema_model=ema_model if use_ema else None,
            global_step=global_step,
            backbone_frozen=(freeze_epochs > 0 and epoch < freeze_epochs),
        )

        val_model = ema_model if (use_ema and ema_model is not None) else model
        val_loss, val_acc = evaluate(val_model, val_loader, criterion, device)
        scheduler.step()
        elapsed = time.time() - t0
        lr = float(optimizer.param_groups[0]["lr"])

        print(
            f"Epoch {epoch + 1:02d}/{cfg.epochs} | "
            f"train_loss={train_loss:.4f} train_acc={train_acc:.4f} | "
            f"val_loss={val_loss:.4f} val_acc={val_acc:.4f} | "
            f"lr={lr:.2e} | {elapsed:.1f}s"
        )

        if not args.no_mlflow:
            mlflow.log_metrics(
                {
                    "train_loss": train_loss,
                    "train_acc": train_acc,
                    "val_loss": val_loss,
                    "val_acc": val_acc,
                    "lr": lr,
                },
                step=epoch,
            )

        if epoch == swa_start:
            swa_model = AveragedModel(val_model)
            print(f"SWA started (epoch {epoch + 1})")
        elif epoch > swa_start and swa_model is not None:
            swa_model.update_parameters(val_model)

        is_improvement = val_acc > best_val_acc
        is_tie_break = (val_acc == best_val_acc) and (train_acc > best_train_acc)

        if is_improvement or is_tie_break:
            if is_improvement:
                best_val_acc = val_acc
                best_train_acc = train_acc
                patience_counter = 0
                print(f"  New best model: {best_path}")
            else:
                best_train_acc = train_acc
                patience_counter = 0
                print(f"  Tie-break best model (train_acc={train_acc:.4f})")

            torch.save(
                {
                    "epoch": epoch,
                    "model_state": val_model.state_dict(),
                    "val_acc": val_acc,
                    "train_acc": train_acc,
                    "num_classes": model_cfg.num_classes,
                    "classes": CLASSES,
                },
                best_path,
            )
        else:
            patience_counter += 1
            if patience_counter >= cfg.early_stopping_patience:
                print(f"Early stopping ({patience_counter} epochs without improvement)")
                break

    print(f"\nBest val_acc: {best_val_acc:.4f}")

    if swa_model is not None:
        print("Updating SWA BatchNorm statistics...")
        update_bn(train_loader, swa_model, device=device)
        _, swa_val_acc = evaluate(swa_model, val_loader, criterion, device)
        print(f"SWA val_acc: {swa_val_acc:.4f}")
        if swa_val_acc > best_val_acc:
            best_val_acc = swa_val_acc
            torch.save(
                {
                    "epoch": cfg.epochs - 1,
                    "model_state": swa_model.module.state_dict(),
                    "val_acc": swa_val_acc,
                    "train_acc": 0.0,
                    "num_classes": model_cfg.num_classes,
                    "classes": CLASSES,
                },
                best_path,
            )
            print(f"SWA checkpoint saved: {best_path}")

    if not args.no_mlflow:
        try:
            log_model = build_model(
                model_name=model_cfg.model_name,
                num_classes=model_cfg.num_classes,
                pretrained=False,
                dropout=model_cfg.dropout,
            )
            if best_path.exists():
                ckpt = torch.load(best_path, map_location="cpu", weights_only=False)
                log_model.load_state_dict(ckpt["model_state"])
            log_model.eval()
            mlflow.log_metric("best_val_acc", best_val_acc)
            try:
                mlflow.log_artifact(str(best_path), artifact_path="checkpoint")
                mlflow.pytorch.log_model(
                    log_model,
                    "model",
                    registered_model_name=f"chefai-{model_cfg.model_name}",
                )
                print("MLflow artifact and champion model logged.")
            except Exception as e:
                print(f"WARN: MLflow artifact upload failed (local checkpoint safe): {e}")
        finally:
            mlflow.end_run()


if __name__ == "__main__":
    main()
```

---

## `src/models/21_evaluate.py`

Size: 4,342 bytes

```python
"""Test-set evaluation with 4-view TTA, classification report, and confusion matrix.

Usage:
    poetry run python -m src.models.21_evaluate
"""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import classification_report, confusion_matrix
from torch.utils.data import DataLoader

from src.models.config import CLASSES, MODELS_DIR, PROCESSED_DIR, ModelConfig
from src.models.dataset import FoodDataset, get_eval_transforms
from src.models.model import build_model


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate model on test split with TTA.")
    parser.add_argument("--checkpoint", type=str, default=str(MODELS_DIR / "best_model.pt"))
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    ckpt = torch.load(args.checkpoint, map_location=device, weights_only=False)
    print(f"Checkpoint: {args.checkpoint} (val_acc={ckpt.get('val_acc', '?')})")

    ckpt_classes = ckpt.get("classes")
    classes: list[str] = list(ckpt_classes) if isinstance(ckpt_classes, list) else list(CLASSES)
    class_to_idx: dict[str, int] = {name: i for i, name in enumerate(classes)}
    idx_to_class: dict[int, str] = dict(enumerate(classes))

    model_cfg = ModelConfig()
    model = build_model(
        model_name=model_cfg.model_name,
        num_classes=len(classes),
        pretrained=False,
        dropout=model_cfg.dropout,
    )
    model.load_state_dict(ckpt["model_state"])
    model = model.to(device).eval()

    test_ds = FoodDataset(PROCESSED_DIR, "test", class_to_idx, get_eval_transforms())
    loader = DataLoader(test_ds, batch_size=args.batch_size, shuffle=False, num_workers=2)
    print(f"Test samples: {len(test_ds)}")

    preds_list: list[int] = []
    labels_list: list[int] = []
    with torch.no_grad():
        for images, labels in loader:
            mask = labels >= 0
            if not mask.any():
                continue
            images = images[mask].to(device)
            labels = labels[mask].to(device)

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
            probs_list = [model(v).softmax(dim=1) for v in views]
            avg_probs = torch.stack(probs_list, dim=0).mean(dim=0)

            preds = avg_probs.argmax(dim=1)
            preds_list.extend(int(x) for x in preds.cpu().tolist())
            labels_list.extend(int(x) for x in labels.cpu().tolist())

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

Size: 5,295 bytes

```python
"""GradCAM explainability heatmap generator (CPU-friendly for low-VRAM GPUs).

Usage:
    CUDA_VISIBLE_DEVICES="" poetry run python -m src.models.22_explain --n-samples 8
"""

from __future__ import annotations

import argparse

import matplotlib.pyplot as plt
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader

from src.models.config import CLASSES, MODELS_DIR, PROCESSED_DIR, ModelConfig
from src.models.dataset import FoodDataset, get_eval_transforms
from src.models.model import build_model, get_target_layer


class GradCAM:
    """Minimal GradCAM attribution wrapper for convolutional layers."""

    def __init__(self, model: nn.Module, target_layer: nn.Module) -> None:
        self.model = model
        self.activations: torch.Tensor | None = None
        self.gradients: torch.Tensor | None = None
        target_layer.register_forward_hook(self._save_activation)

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
    parser.add_argument("--checkpoint", type=str, default=str(MODELS_DIR / "best_model.pt"))
    parser.add_argument("--n-samples", type=int, default=8)
    args = parser.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Device: {device}")

    ckpt = torch.load(args.checkpoint, map_location=device, weights_only=False)
    print(f"Checkpoint: {args.checkpoint} (val_acc={ckpt.get('val_acc', '?')})")

    ckpt_classes = ckpt.get("classes")
    classes: list[str] = list(ckpt_classes) if isinstance(ckpt_classes, list) else list(CLASSES)
    class_to_idx: dict[str, int] = {name: i for i, name in enumerate(classes)}
    idx_to_class: dict[int, str] = dict(enumerate(classes))

    model_cfg = ModelConfig()
    num_classes = (
        len(ckpt_classes)
        if isinstance(ckpt_classes, list) and ckpt_classes
        else int(ckpt.get("num_classes", model_cfg.num_classes))
    )
    model = build_model(
        model_name=model_cfg.model_name,
        num_classes=num_classes,
        pretrained=False,
        dropout=model_cfg.dropout,
    )
    model.load_state_dict(ckpt["model_state"])
    model = model.to(device).eval()

    test_ds = FoodDataset(PROCESSED_DIR, "test", class_to_idx, get_eval_transforms())
    loader = DataLoader(test_ds, batch_size=args.n_samples, shuffle=True, num_workers=0)
    images, labels = next(iter(loader))

    mask = labels >= 0
    images = images[mask]
    labels = labels[mask]
    if len(images) == 0:
        raise RuntimeError("No valid test samples found for GradCAM")
    print(f"Generating GradCAM for {len(images)} samples")

    target_layer = get_target_layer(model)
    gradcam = GradCAM(model, target_layer)
    cam = gradcam.generate(images.to(device))

    cam_resized = (
        F.interpolate(cam.unsqueeze(1), size=(224, 224), mode="bilinear", align_corners=False)
        .squeeze(1)
        .cpu()
        .numpy()
    )

    n_plot = len(images)
    n_rows = (n_plot + 3) // 4
    fig, axes = plt.subplots(n_rows * 2, 4, figsize=(16, 4 * n_rows * 2))

    for i in range(n_plot):
        row = (i // 4) * 2
        col = i % 4

        img = images[i].cpu().permute(1, 2, 0).numpy()
        img = (img - img.min()) / (img.max() - img.min() + 1e-8)
        true_name = idx_to_class[int(labels[i].item())]

        axes[row, col].imshow(img)
        axes[row, col].set_title(f"True: {true_name}", fontsize=8)
        axes[row, col].axis("off")

        axes[row + 1, col].imshow(img)
        axes[row + 1, col].imshow(cam_resized[i], cmap="jet", alpha=0.5)
        axes[row + 1, col].set_title("GradCAM attribution", fontsize=8)
        axes[row + 1, col].axis("off")

    plt.tight_layout()
    out = MODELS_DIR / "shap_heatmap.png"
    plt.savefig(out, dpi=100, bbox_inches="tight")
    plt.close(fig)
    print(f"\nGradCAM heatmap saved: {out}")


if __name__ == "__main__":
    main()
```

---

## `src/models/23_tune.py`

Size: 4,567 bytes

```python
"""Optuna hyperparameter optimization compatible with 2 GB VRAM GPUs.

Usage:
    poetry run python -m src.models.23_tune --n-trials 5 --timeout 3600
"""

from __future__ import annotations

import argparse
import time

import mlflow
import optuna
import torch
from torch.amp import GradScaler
from torch.optim import AdamW
from torch.optim.lr_scheduler import CosineAnnealingLR
from torch.utils.data import DataLoader

from src.models.config import CLASS_TO_IDX, MODELS_DIR, TrainConfig
from src.models.dataset import FoodDataset, get_eval_transforms, get_train_transforms
from src.models.engine import evaluate, set_seed, train_one_epoch
from src.models.model import build_model

HPO_EPOCHS = 5


def objective(trial: optuna.Trial, cfg: TrainConfig, device: torch.device) -> float:
    """Evaluate a single Optuna hyperparameter trial."""
    lr = trial.suggest_float("lr", 1e-4, 3e-3, log=True)
    weight_decay = trial.suggest_float("weight_decay", 1e-6, 1e-3, log=True)
    batch_size = int(trial.suggest_categorical("batch_size", [4, 6, 8]))
    dropout = trial.suggest_float("dropout", 0.1, 0.4)

    set_seed(cfg.seed)
    train_ds = FoodDataset(cfg.data_dir, "train", CLASS_TO_IDX, get_train_transforms())
    val_ds = FoodDataset(cfg.data_dir, "val", CLASS_TO_IDX, get_eval_transforms())
    train_loader = DataLoader(
        train_ds,
        batch_size=batch_size,
        shuffle=True,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
        drop_last=True,
    )
    val_loader = DataLoader(
        val_ds,
        batch_size=batch_size,
        shuffle=False,
        num_workers=cfg.num_workers,
        pin_memory=cfg.pin_memory,
    )

    model = build_model(pretrained=True, dropout=dropout).to(device)
    criterion = torch.nn.CrossEntropyLoss(label_smoothing=0.1)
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


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Optuna hyperparameter tuning.")
    parser.add_argument("--n-trials", type=int, default=20)
    parser.add_argument("--timeout", type=int, default=3600)
    args = parser.parse_args()

    cfg = TrainConfig()
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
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
            f.write(f"# HPO epochs: {HPO_EPOCHS}, label_smoothing=0.1\n")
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

Size: 2,362 bytes

```python
"""ChefAI - Model konfigurasyonu."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from src.utils import MODELS_DIR, PROCESSED_DIR, RAW_DIR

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
    if not RAW_DIR.exists():
        return sorted(FALLBACK_CLASSES)

    classes = sorted(
        p.name
        for p in RAW_DIR.iterdir()
        if p.is_dir()
        and not p.name.startswith((".", "_"))
        and p.name not in {"removed", "removed_v1", "suspicious", "reports"}
    )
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
    num_workers: int = 1  # RAM tasarrufu
    pin_memory: bool = False  # 7.5GB RAM'de pin_mem swap'e iter, kapat

    # Training
    epochs: int = 50
    batch_size: int = 8
    grad_accum_steps: int = 4  # efektif batch = 32
    learning_rate: float = 1e-3
    weight_decay: float = 1e-5
    early_stopping_patience: int = 12

    # Optimizations
    mixed_precision: bool = True

    # Paths
    output_dir: Path = MODELS_DIR
    checkpoint_name: str = "best_model.pt"

    # MLflow
    mlflow_tracking_uri: str = "http://localhost:5000"
    mlflow_experiment: str = "chefai-food-classification"
    mlflow_run_name: str = ""

    # Seed
    seed: int = 42
```

---

## `src/models/dataset.py`

Size: 2,991 bytes

```python
"""ChefAI - PyTorch Dataset ve transform'lar."""

from __future__ import annotations

from pathlib import Path

import torch
from PIL import Image
from torch.utils.data import Dataset
from torchvision import transforms

IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]
VALID_EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def get_train_transforms(image_size: int = 224) -> transforms.Compose:
    # 200/sinif icin daha yumusak augmentation
    return transforms.Compose(
        [
            # 256x185 crop'lu siniflar var -> scale (0.85,1.0) hepsini kapsar
            # Ama daha agresif crop ile model detaydan çok şekle odaklanır
            transforms.RandomResizedCrop(image_size, scale=(0.70, 1.0)),  # 0.7→0.85
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.RandomRotation(10),  # 15→10
            # RandomAffine KALDIRILDI (rotation zaten var, shear zararli)
            transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.3),
            # RandomGrayscale KALDIRILDI (yemek rengi kritik)
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGENET_MEAN, std=IMAGENET_STD),
            transforms.RandomErasing(p=0.15, scale=(0.02, 0.15)),  # 0.3→0.15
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
            raise FileNotFoundError(f"Split bulunamadi: {self.root}")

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
                img = img.convert("RGB")
                if self.transform:
                    img = self.transform(img)
                return img, label
        except Exception:
            # Bozuk: -1 label ile skip edilecek
            return torch.zeros(3, self.image_size, self.image_size), -1
```

---

## `src/models/engine.py`

Size: 6,619 bytes

```python
"""Shared training and evaluation loops, MixUp/CutMix, and EMA helpers."""

from __future__ import annotations

import random

import numpy as np
import torch
import torch.nn as nn
from torch.amp import GradScaler, autocast
from torch.utils.data import DataLoader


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
        for ema_p, p in zip(ema_model.parameters(), model.parameters(), strict=False):
            ema_p.data.mul_(decay).add_(p.data, alpha=1.0 - decay)
        for ema_b, b in zip(ema_model.buffers(), model.buffers(), strict=False):
            ema_b.data.copy_(b.data)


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
        try:
            head_module = model.get_classifier()  # type: ignore[operator]
            head_module_ids = {id(m) for m in head_module.modules()}
        except AttributeError:
            head_module_ids = {
                id(m)
                for n, m in model.named_modules()
                if n.startswith(("classifier", "head", "fc"))
            }
        for _, module in model.named_modules():
            if id(module) not in head_module_ids:
                module.eval()
    else:
        for module in model.modules():
            if isinstance(module, nn.BatchNorm1d | nn.BatchNorm2d):
                module.eval()

    total_loss = 0.0
    correct = 0.0
    total = 0
    optimizer.zero_grad(set_to_none=True)
    num_batches = len(loader)

    for step, (images, labels) in enumerate(loader):
        mask = labels >= 0
        if not mask.any():
            continue
        images = images[mask].to(device, non_blocking=True)
        labels = labels[mask].to(device, non_blocking=True)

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

        is_last = (step + 1) == num_batches
        if (step + 1) % accum_steps == 0 or is_last:
            if scaler is not None:
                scaler.step(optimizer)
                scaler.update()
            else:
                optimizer.step()
            optimizer.zero_grad(set_to_none=True)

            if ema_model is not None:
                update_ema(ema_model, model, global_step=global_step)
                global_step += 1

        total_loss += float(loss.item()) * accum_steps * images.size(0)
        preds = logits.argmax(dim=1)
        if mix_info is not None:
            labels_b, lam = mix_info
            correct += float(
                (lam * (preds == labels).float() + (1.0 - lam) * (preds == labels_b).float())
                .sum()
                .item()
            )
        else:
            correct += float((preds == labels).sum().item())
        total += int(labels.size(0))

    return total_loss / max(total, 1), correct / max(total, 1), global_step


@torch.no_grad()
def evaluate(
    model: nn.Module,
    loader: DataLoader[tuple[torch.Tensor, torch.Tensor]],
    criterion: nn.Module,
    device: torch.device,
) -> tuple[float, float]:
    """Evaluate model loss and top-1 accuracy over a validation or test DataLoader."""
    model.eval()
    total_loss = 0.0
    correct = 0
    total = 0

    for images, labels in loader:
        mask = labels >= 0
        if not mask.any():
            continue
        images = images[mask].to(device, non_blocking=True)
        labels = labels[mask].to(device, non_blocking=True)

        logits = model(images)
        loss = criterion(logits, labels)
        total_loss += float(loss.item()) * images.size(0)
        preds = logits.argmax(dim=1)
        correct += int((preds == labels).sum().item())
        total += int(labels.size(0))

    return total_loss / max(total, 1), correct / max(total, 1)
```

---

## `src/models/model.py`

Size: 1,023 bytes

```python
"""ChefAI - EfficientNetV2-B0 model tanimi."""

from __future__ import annotations

from typing import cast

import timm
import torch.nn as nn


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
```

---

## `src/utils.py`

Size: 2,951 bytes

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
SUSPICIOUS_DIR = DATA_DIR / "suspicious"
REPORT_DIR = DATA_DIR / "reports"
MODELS_DIR = PROJECT_ROOT / "models"

IMAGE_EXTENSIONS: set[str] = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif"}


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


def human_size(n: float) -> str:
    """Format byte size into a human-readable unit."""
    for unit in ["B", "KB", "MB", "GB"]:
        if n < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} TB"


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

Size: 2,909 bytes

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
    assert api_main._normalize_allergen_key(raw_key) == expected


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
```

---

## `tests/test_smoke.py`

Size: 370 bytes

```python
"""
ChefAI - Temel smoke test.

Amac: CI'da pytest'in bos test seti ile hata vermesini engellemek.
Model asamasi ilerledikce gercek testler bu klasore eklenecek.
"""


def test_smoke() -> None:
    """Proje iskeleti saglikli mi?"""
    assert True


def test_src_importable() -> None:
    """src paketi import edilebilmeli."""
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

Size: 14,993 bytes

_(Content was not included by reta export)_

---

## `poetry.lock`

Size: 889,963 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/02_filter_broken.cpython-312.pyc`

Size: 8,502 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/03_deduplicate.cpython-312.pyc`

Size: 4,031 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/04_trim.cpython-312.pyc`

Size: 3,812 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/06_split.cpython-312.pyc`

Size: 4,234 bytes

_(Content was not included by reta export)_

---

## `src/data/__pycache__/07_renumber.cpython-312.pyc`

Size: 6,227 bytes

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

Size: 3,687 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/dataset.cpython-312.pyc`

Size: 4,449 bytes

_(Content was not included by reta export)_

---

## `src/models/__pycache__/model.cpython-312.pyc`

Size: 1,661 bytes

_(Content was not included by reta export)_

---

## `data/`

Size: 2,619,582,157 bytes

_(Directory content was not included by reta export)_

---

## `exports/`

Size: 152,483 bytes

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
