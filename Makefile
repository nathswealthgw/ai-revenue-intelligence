SHELL := /bin/bash

.PHONY: install-backend install-frontend lint test train up down

install-backend:
	cd backend && pip install -r requirements.txt

install-frontend:
	cd frontend && npm install

lint:
	cd backend && ruff check app tests
	cd frontend && npm run lint

test:
	cd backend && pytest -q

train:
	cd backend && python scripts/train.py

up:
	docker-compose up --build -d

down:
	docker-compose down -v
