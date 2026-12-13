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
