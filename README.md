# Todo API by faust (angel_xranytel)

REST API для управления задачами с JWT авторизацией.

## Функционал
- Регистрация / логин пользователя
- JWT токен для доступа
- CRUD операции с задачами (только свои)
- Пагинация и фильтрация по статусу
- Валидация через Pydantic

## Запуск без Docker

```bash
python -m venv venv
source venv/bin/activate  # или venv\Scripts\activate на Windows
pip install -r requirements.txt
uvicorn app.main:app --reload