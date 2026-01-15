# Video API

Тестовое задание: REST API сервис для работы с базой данных видео.  
Предоставляет методы для добавления, получения и
обновления информации о видео в PostgreSQL.

## Стек технологий

- Python 3.10
- FastAPI
- Pydantic v2
- SQLAlchemy 2.0
- PostgreSQL 16
- Docker, docker-compose

## Запуск проекта

### Требования
- Docker
- Docker Compose

### Конфигурация

Конфигурация приложения задаётся через переменные окружения.

Все необходимые переменные перечислены в файле `.env.example`.

Перед запуском проекта необходимо создать файл `.env`:

```bash
cp .env.example .env
```
### Запуск

В корне проекта выполнить:

```bash
docker compose up --build
```

После успешного запуска будет доступно:

- API по адресу: http://localhost:8000
- Swagger документация по адресу: http://localhost:8000/docs
- PostgreSQL на порте 5432 (Таблица **videos** создается при отсутствии)

## API эндпоинты и примеры использования

### Создать запись о видео

*POST /videos*

```bash
curl -X POST "http://localhost:8000/videos" \ 
  -H "Content-Type: application/json" \ 
  -d '{ 
    "video_path": "/storage/camera1/2024-01-15_10-30-00.mp4", 
    "start_time": "2024-01-15T10:30:00", 
    "duration": "PT1H", 
    "camera_number": 1, 
    "location": "Entrance" 
  }'
```
У видео есть **статус**, который при создании записи автоматически устанавливается в **"new"**

### Получить записи о видео

#### Получить все видео

*GET /videos*

```bash
curl "http://localhost:8000/videos"
```

#### Получить видео с фильтрацией

Допустимые фильтры:
- status
- camera_number
- location
- start_time_from
- start_time_to

```bash
curl "http://localhost:8000/videos?
camera_number=1&camera_number=2&status=new&status=transcoded&location=Entra
nce&location=Exit"
```

#### Получить видео по ID

*GET /videos/{video_id}*

```bash
curl "http://localhost:8000/videos/1"
```

#### Обновить статус

*PATCH /videos/{video_id}/status*

Допустимые значения статуса:

- new
- transcoded
- recognized

```bash
curl -X PATCH "http://localhost:8000/videos/1/status" \ 
  -H "Content-Type: application/json" \ 
  -d '{"status": "transcoded"}'
```
