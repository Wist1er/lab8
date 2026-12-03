Кондратенко Никита Денисович, группа 221341, вариант 8, лабораторная №8

Выполненные задания:

### Средней сложности

- №8 — написать простой модуль с CLI argparse.
- №10 — описать архитектуру MVC для приложения.
- №4 — реализовать TDD для калькулятора.

### Повышенной сложности

- №8 — интегрировать внешний ИИ API.
- №1 — реализовать мини-микросервис (FastAPI).

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## CLI argparse

```bash
python cli.py add 10 5
python cli.py multiply 4 7
```

## FastAPI-микросервис

```bash
uvicorn app:app --reload
```

После запуска документация Swagger доступна по адресу:

```text
http://127.0.0.1:8000/docs
```

## Внешний ИИ API

Модуль `ai_client.py` интегрирован с OpenAI Responses API.

API-ключ не хранится в репозитории. Для реального запроса задайте переменную окружения:

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="ваш_ключ"
python ai_demo.py "Напиши одно предложение о Python"
```

Git Bash:

```bash
export OPENAI_API_KEY="ваш_ключ"
python ai_demo.py "Напиши одно предложение о Python"
```

Модель можно переопределить через `OPENAI_MODEL`.

## Тесты

```bash
pytest -q
```

Тест ИИ-клиента использует mock и не отправляет реальный запрос во внешний API.
