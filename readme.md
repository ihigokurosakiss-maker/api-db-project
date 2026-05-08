# API + Database Integration Testing

## 📌 Описание проекта

Интеграционный QA-проект для тестирования взаимодействия REST API и PostgreSQL.

Проект демонстрирует:
- создание пользователя через API
- сохранение данных в базе
- автоматическую проверку данных через pytest

---

## 🛠 Стек технологий

- Python
- Flask
- pytest
- requests
- PostgreSQL
- psycopg2

---

## 📂 Структура проекта

api-db-project/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── tests/
│ └── test_api_db.py

---

## 🚀 Функциональность

### API:
- POST /users

### Тест:
- создание пользователя
- проверка статус-кода
- проверка записи в PostgreSQL

---

## ⚙ Как запустить проект

### 1. Установить зависимости

pip install -r requirements.txt

---

### 2. Создать таблицу

```sql id="1ydm5m"
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name TEXT,
    email TEXT
);


### 3. Запустить Flask API

python app.py
``` id="qeqn3t"
---

### 4. Запустить тесты

pytest

---

## 💡 Что демонстрирует проект

- API testing
- Integration testing
- Работа с PostgreSQL
- Автоматизация тестирования на Python
- Проверка данных в БД
