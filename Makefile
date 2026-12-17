.PHONY: up down logs health

up:
	docker compose up -d

down:
	docker compose down

logs:
	docker compose logs -f

health:
	docker compose ps
	docker exec codearena-postgres pg_isready -U codearena -d core_db
	docker exec codearena-postgres psql -U codearena -l
	docker exec codearena-redis redis-cli ping
	docker exec codearena-redis redis-cli INFO persistence
