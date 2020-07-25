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
SHELL := /bin/bash
UNAME           := $(shell uname -s)


define BROWSER_PYSCRIPT
import os, webbrowser, sys

try:
	from urllib import pathname2url
except:
	from urllib.request import pathname2url

webbrowser.open("file://" + pathname2url(os.path.abspath(sys.argv[1])))
endef
define PRINT_HELP_PYSCRIPT
import re, sys

for line in sys.stdin:
	match = re.match(r'^([a-zA-Z_-]+):.*?## (.*)$$', line)
	if match:
		target, help = match.groups()
		print("* %-20s %s" % (target, help))
endef

BROWSER := python3 -c "$$BROWSER_PYSCRIPT"

# Targets

help:  ## Display help message
	@python -c "$$PRINT_HELP_PYSCRIPT" < $(MAKEFILE_LIST)
debug: ## Debug Makefile itself
	@echo ${UNAME}
docker-build:  ## Build Docker image
	@echo "Build docker image"
docker-run: ## Run Docker image in localhost
	@echo "Run docker image"
lint: ## Check code style
	@echo "Linter"
test: ## Run tests with
	@echo "Test"
coverage: ## Run code coverage
	@echo "Coverage"
dependencies: ## Install dependencies
	@echo "Install dependencies"

