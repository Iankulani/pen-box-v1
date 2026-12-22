# ============================================================================
# pen-Box-v1 Makefile
# ============================================================================
.PHONY: help install check test lint security build run clean

# Variables
PYTHON := python3
PIP := pip3
DOCKER := docker
IMAGE_NAME := pen-box-v1
IMAGE_TAG := latest

help: ## Show this help message
	@echo "pen-Box-v1 - Available commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install Python dependencies
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

check: ## Run requirements check
	$(PYTHON) requirements-check.py

test: ## Run test suite
	$(PYTHON) test-commands.py --test

test-verbose: ## Run tests with verbose output
	$(PYTHON) -m pytest test-commands.py -v

demo: ## Show command demo
	$(PYTHON) test-commands.py --demo

lint: ## Run code linter
	$(PIP) install flake8
	flake8 pen_box_v1.py --max-line-length=120 --ignore=E501,W503,E203

security: ## Run security scans
	$(PIP) install bandit safety
	bandit -r pen_box_v1.py
	safety check -r requirements.txt

build: ## Build Docker image
	$(DOCKER) build -t $(IMAGE_NAME):$(IMAGE_TAG) .

run: ## Run Docker container in interactive mode
	$(DOCKER) run -it --rm \
		--cap-add=NET_ADMIN \
		--cap-add=NET_RAW \
		--cap-add=NET_BIND_SERVICE \
		$(IMAGE_NAME):$(IMAGE_TAG)

run-analysis: ## Run analysis on specific IP (IP=8.8.8.8)
	$(DOCKER) run --rm \
		--cap-add=NET_ADMIN \
		--cap-add=NET_RAW \
		$(IMAGE_NAME):$(IMAGE_TAG) \
		--analyze $(or $(IP),8.8.8.8)

clean: ## Clean up temporary files
	rm -rf __pycache__ .pytest_cache .coverage htmlcov
	rm -rf penbox_temp/* test_reports/* test_graphics/*
	rm -f test_*.db bandit-report.json safety-report.json
	find . -type f -name "*.pyc" -delete

clean-all: clean ## Clean everything including data
	rm -rf .penbox penbox_reports
	$(DOCKER) rmi $(IMAGE_NAME):$(IMAGE_TAG) 2>/dev/null || true

docker-compose-up: ## Start with docker-compose
	docker-compose up -d

docker-compose-down: ## Stop docker-compose
	docker-compose down

all: install check test ## Run full pipeline locally
