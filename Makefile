.PHONY: up down restart build logs test shell db-shell

up:
	docker-compose up -d

down:
	docker-compose down

restart:
	docker-compose restart

build:
	docker-compose build

logs:
	docker-compose logs -f

logs-api:
	docker-compose logs -f backend

logs-web:
	docker-compose logs -f frontend

test:
	docker-compose exec backend pytest

db-shell:
	docker-compose exec db psql -U postgres -d insurance_db

api-shell:
	docker-compose exec backend bash

migrate:
	docker-compose exec backend alembic upgrade head

makemigrations:
	docker-compose exec backend alembic revision --autogenerate -m "auto"
