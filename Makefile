# Standalone ontology workspace (copied from ESGOnt1_mvp/Makefile, ontology targets only).
# PY defaults to ./venv; override with: make ontology-shapes PY=python3
PY ?= venv/bin/python
.PHONY: help ontology-inventory ontology-validate ontology-report ontology-release ontology-shapes ontology-check

help: ## Show help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-24s\033[0m %s\n", $$1, $$2}'

ontology-inventory: ## Run ontology inventory (rdflib)
	$(PY) scripts/ontology/inventory.py

ontology-validate: ## Syntax validation (Jena RIOT + rdflib)
	bash scripts/ontology/validate.sh

ontology-report: ## ROBOT reason + report via Docker
	bash scripts/ontology/robot-check.sh

ontology-release: ## Build ontology release artifacts
	bash scripts/ontology/release.sh

ontology-shapes: ## SHACL shapes + mapping tests
	$(PY) -m pytest tests/test_shacl.py tests/test_mapping_loader.py -v

ontology-check: ontology-inventory ontology-validate ontology-report ontology-shapes ## Run all ontology checks
	@echo "ontology-check complete"
