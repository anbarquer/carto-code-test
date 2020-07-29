# Makefile for carto-code-test
# Copyright CARTO
# Licence MIT


.PHONY: help \
		debug \
		docker-build \
		docker-run \
		lint \
		test \
		coverage \
		dependencies


.EXPORT_ALL_VARIABLES:
SHELL 			:= /bin/bash
UNAME           := $(shell uname -s)


define PRINT_HELP_PYSCRIPT
import re, sys

for line in sys.stdin:
	match = re.match(r'^([a-zA-Z_-]+):.*?## (.*)$$', line)
	if match:
		target, help = match.groups()
		print("* %-20s %s" % (target, help))
endef


help:  ## Display help message
	@python -c "$$PRINT_HELP_PYSCRIPT" < $(MAKEFILE_LIST)

debug: ## Debug Makefile itself
	@echo ${UNAME}

dockerize:  ## Build Docker image
	@docker build -t carto_code_test .

docker-run: ## Run Docker image in localhost
	source .env; \
	docker run -d -p ${SERVER_PORT}:${SERVER_PORT} -t carto_code_test; \

lint: ## Check code style
	@source bin/activate; \
	flake8 carto_code_test tests; \

test: ## Run tests with
	@source bin/activate; \
	py.test ./tests; \

coverage: ## Run code coverage
	@source bin/activate; \
	coverage run --source=./carto_code_test --omit=*/site-packages/* --branch -m pytest ./tests; \
	coverage report -m; \

dependencies: ## Install dependencies
	@python3 -m venv . ; \
	source bin/activate; \
	python3 -m pip install --upgrade pip; \
	pip install -r requirements.txt; \

