# Aiohttp API для объявлений

## Запуск

```bash
# 1. Запустить БД и приложение
docker-compose up --build -d

# 2. Проверить работу
python client.py
```
## Остановка
```bash
docker-compose down
```
## .env
```bash
POSTGRES_USER=user
POSTGRES_PASSWORD=123
POSTGRES_DB=db_aiohttp
POSTGRES_HOST=localhost
POSTGRES_PORT=5431
```
## Примеры запросов
```bash
# Создать объявление
curl -X POST http://localhost:8080/ads \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","description":"Desc","owner_id":1}'

# Получить объявление
curl http://localhost:8080/ads/1

# Обновить
curl -X PATCH http://localhost:8080/ads/1 \
  -H "Content-Type: application/json" \
  -d '{"title":"New Title"}'

# Удалить
curl -X DELETE http://localhost:8080/ads/1
```
Представлены в client.py