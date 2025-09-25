# Q&A API Service

## Быстрый старт с Docker
1. Клонируйте репозиторий:
git clone <repository_url>
cd qa-api-service

2. Запустите сервисы:
docker-compose up --build

3. Подождите, пока сервисы запустятся.
4. API будет доступен:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health check: http://localhost:8000/health


## API Эндпоинты
### Вопросы (Questions)
- `GET /api/v1/questions/` — получить список всех вопросов
- `POST /api/v1/questions/` — создать новый вопрос (поле text)
- `GET /api/v1/questions/{id}` — получить вопрос и все ответы к нему
- `DELETE /api/v1/questions/{id}` — удалить вопрос и все его ответы

### Ответы (Answers)
- `POST /api/v1/questions/{id}/answers/` — добавить ответ (поля user_id, text)
- `GET /api/v1/answers/{id}` — получить конкретный ответ
- `DELETE /api/v1/answers/{id}` — удалить ответ




