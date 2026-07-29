# Мини-карточка лида CRM (тестовое задание)

Отдельный проект на **FastAPI + SQLite** для добавления лидов в CRM.

## Установка

```bash
cd Y:\crm_lead_card
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
python -m crm_lead_card
```

Откройте в браузере: **http://127.0.0.1:8770**

Порт: `set CRM_LEAD_PORT=8780` (Windows) или `export CRM_LEAD_PORT=8780` (Linux/Mac).

## Что реализовано по ТЗ

| Требование | Реализация |
|------------|------------|
| Поля формы (имя, телефон, источник, ответственный, этап, «Запрошено ТЗ», «Сохранить») | `crm_lead_card/templates/index.html` |
| Проверка имени и телефона | JS в шаблоне + Pydantic в `schemas.py` |
| Сообщение об ошибке | Блок `#form-error` |
| Карточка лида ниже формы | `#leads-list`, данные из `GET /api/leads` |
| Сохранение после F5 | SQLite `crm_lead_card/data/leads.db` |
| **Бонус: API-запрос** | `fetch POST /api/leads` в JS + заглушка `POST /api/leads/webhook-log` |

## Где что в коде

| Часть | Файл |
|-------|------|
| **Интерфейс** | `crm_lead_card/templates/index.html` |
| **Логика кнопки «Сохранить»** | JS в `index.html` + `POST /api/leads` в `main.py` |
| **Сохранение данных** | `models.py`, `database.py`, `create_lead()` в `main.py` |

## API-запрос (бонус)

### JavaScript

```javascript
fetch("http://127.0.0.1:8770/api/leads", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    client_name: "Мария",
    phone: "+7 999 000-11-22",
    source: "warm",
    responsible: "mop",
    stage: "qualified",
    tz_requested: true,
  }),
});
```

**Куда уходит:** на локальный FastAPI (`crm_lead_card/main.py`) → запись в SQLite.

### Python (httpx)

```python
import httpx

payload = {
    "client_name": "Мария",
    "phone": "+7 999 000-11-22",
    "source": "warm",
    "responsible": "mop",
    "stage": "qualified",
    "tz_requested": True,
}

response = httpx.post("http://127.0.0.1:8770/api/leads", json=payload)
print(response.status_code, response.json())
```

## Проверка (чеклист для демо)

1. Открыть http://127.0.0.1:8770 — форма отображается.
2. «Сохранить» с пустыми полями — ошибка.
3. Заполнить имя и телефон — карточка появляется.
4. F5 — карточка остаётся.
5. DevTools → Network — `POST /api/leads`.

## Автотесты

```bash
pytest -q
```

## Структура проекта

```
crm_lead_card/          ← корень репозитория (Y:\crm_lead_card)
├── crm_lead_card/      ← Python-пакет
├── tests/
├── requirements.txt
└── README.md
```
