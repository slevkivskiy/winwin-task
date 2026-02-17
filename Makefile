.PHONY: up down logs test

# Запустити все
up:
	docker compose up -d --build

# Зупинити все
down:
	docker compose down -v

# Подивитися логи
logs:
	docker compose logs -f

# Тест
test:
	@echo "🔍 Testing single request..."
	@curl -s -i http://localhost:8080/healthz
	@echo "\n\n🌊 Starting Flood Test (Expect 429 Too Many Requests)..."
	@for i in {1..20}; do curl -s -o /dev/null -w "%{http_code}\n" http://localhost:8080/healthz; done | sort | uniq -c