.PHONY: run up help install venv

PYTHON ?= python3
VENV_DIR ?= .venv
VENV_PYTHON := $(VENV_DIR)/bin/python

help:
	@echo "make run  - run users and todo services locally"
	@echo "make venv - create local virtual environment"
	@echo "make install - install dependencies for both services"
	@echo "make up   - run users and todo via docker compose"

venv:
	@test -x "$(VENV_PYTHON)" || $(PYTHON) -m venv $(VENV_DIR)

install: venv
	@$(VENV_PYTHON) -m pip install --upgrade pip
	@$(VENV_PYTHON) -m pip install -e services/users -e services/todo

run: install
	@mkdir -p data
	@DB_PATH="$(PWD)/data/app.db"; \
	 (cd services/users && APP_SQLITE_PATH="$$DB_PATH" "$(PWD)/$(VENV_PYTHON)" -m uvicorn src.main:app --reload --port 8001) & \
	 (cd services/todo && APP_SQLITE_PATH="$$DB_PATH" USERS_SERVICE_URL="http://localhost:8001" TODO_API_TOKEN="dev-token" "$(PWD)/$(VENV_PYTHON)" -m uvicorn src.main:app --reload --port 8002) & \
	 wait

up:
	docker compose up --build
