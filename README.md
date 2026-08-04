# 🔍 FinDir Competitor Monitor — AI-анализатор конкурентов

Мультимодальное AI-приложение для конкурентной разведки на рынке **аутсорсинга финансового
директора и управленческого учёта для МСБ**. Учебный проект по уроку PEm08 курса
«Промт-инжиниринг» (ZeroCoder), адаптированный под реальный кейс бренда
[FinDir.Moskva](https://t.me/FindirMoscow).

![Python](https://img.shields.io/badge/Python-3.12-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![GPT-4o](https://img.shields.io/badge/ProxyAPI-GPT--4o-purple.svg)
![PyQt6](https://img.shields.io/badge/Desktop-PyQt6-orange.svg)

![Веб-интерфейс: анализ текста конкурента](docs/ui.png)

## Кейс

FinDir.Moskva — консалтинговый бренд (финдиректор на аутсорсе для малого и среднего бизнеса).
Приложение анализирует конкурентов ниши — «Нескучные финансы», Финтабло, ПланФакт, Adesk,
Финолог — и отвечает на вопросы:

- на какой **сегмент клиентов** нацелен конкурент;
- какая у него **модель ценообразования** и прозрачны ли тарифы;
- какими **сигналами доверия** он продаёт (кейсы с цифрами, отзывы, гарантии);
- что FinDir.Moskva стоит **перенять**, а чем **отстроиться**.

## Возможности

- **Анализ текста** (`POST /analyze_text`) — оффер/лендинг конкурента → структурированный JSON:
  сильные и слабые стороны, УТП, целевой сегмент, ценообразование, сигналы доверия, рекомендации.
- **Анализ изображений** (`POST /analyze_image`) — скриншот лендинга или баннер → оценки
  `visual_style_score`, `trust_score`, `pricing_transparency_score` (0–10) + инсайты.
- **Парсинг сайтов** (`POST /parse_demo`) — Selenium открывает страницу в headless Chrome,
  делает скриншот высотой до 3000px (чтобы модель видела тарифы ниже первого экрана)
  и отправляет в Vision-модель.
- **Пакетный анализ ниши** (`POST /parse_competitors`) — прогон по всем конкурентам
  из `backend/config.py` c записью результатов в историю.
- **История** (`GET /history`) — последние 10 анализов.
- **Desktop-версия** — PyQt6-приложение; сборка через PyInstaller
  (`CompetitorMonitor.app` на macOS, `CompetitorMonitor.exe` на Windows).

## Быстрый старт

```bash
git clone https://github.com/Dabman1980/pem08-findir-competitor-monitor.git
cd pem08-findir-competitor-monitor

python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp env.example.txt .env           # и вписать свой ключ ProxyAPI
python run.py
```

Веб-интерфейс: http://localhost:8000 · Документация API: http://localhost:8000/docs
(Swagger UI) и http://localhost:8000/redoc

В `.env` нужен ключ [ProxyAPI](https://proxyapi.ru) (OpenAI-совместимый шлюз, работает из РФ
без VPN):

```env
PROXY_API_KEY=sk-...
OPENAI_MODEL=gpt-4o
OPENAI_VISION_MODEL=gpt-4o
```

## Сбор материалов конкурентов

```bash
python scripts/collect_data.py
```

Скрипт через Selenium сохраняет в `data/` полностраничный скриншот (PNG) и PDF-версию
лендинга каждого конкурента. Материалы в репозиторий не публикуются.

## Пакетный анализ ниши

```bash
curl -X POST http://localhost:8000/parse_competitors
```

URL конкурентов настраиваются в `backend/config.py` → `competitor_urls`.

## Desktop-приложение

```bash
pip install -r desktop/requirements.txt
cd desktop && python build.py
```

На macOS соберётся `desktop/dist/CompetitorMonitor.app`, на Windows —
`CompetitorMonitor.exe`. Перед запуском поднимите backend (`python run.py`).

## Архитектура

```
run.py                  — запуск uvicorn-сервера
backend/
  config.py             — настройки, модели, URL конкурентов
  main.py               — FastAPI: эндпоинты, CORS, логирование
  models/schemas.py     — Pydantic-схемы запросов/ответов
  services/
    openai_service.py   — GPT-4o через ProxyAPI: текст, vision, промпты под нишу
    parser_service.py   — Selenium + headless Chrome, скриншоты
    history_service.py  — история анализов (JSON, синглтон)
frontend/               — веб-интерфейс (HTML + CSS + JS)
desktop/                — PyQt6-приложение + сборка PyInstaller
scripts/collect_data.py — сбор скриншотов/PDF конкурентов в data/
plans/plan.md           — план проекта (фазы)
```

## Технологии

- **Backend**: FastAPI, Python 3.12, Pydantic
- **AI**: GPT-4o (текст + vision) через ProxyAPI
- **Парсинг**: Selenium, headless Chrome, webdriver-manager
- **Frontend**: Vanilla JS, CSS3
- **Desktop**: PyQt6, PyInstaller

## Безопасность

- Ключи API — только в `.env`; файл в `.gitignore` первой строкой.
- Материалы конкурентов (`data/`) и рабочая история (`history.json`) не публикуются.

## Атрибуция

Базовый каркас — [Toxap/pem08](https://github.com/Toxap/pem08) (материал урока PEm08,
ZeroCoder). Адаптация под нишу финансового аутсорсинга: промпты и JSON-поля под МСБ-финансы,
пакетный анализ `/parse_competitors`, полностраничные скриншоты, скрипт сбора данных,
сборка под macOS — Дмитрий ([Dabman1980](https://github.com/Dabman1980)).

## Лицензия

Лицензия на личное использование — см. [LICENSE](LICENSE): личное, учебное и
исследовательское использование свободно, коммерческое — по предварительному письменному
согласованию с автором (Telegram [@DmitryBorisyuk](https://t.me/DmitryBorisyuk)).

⚠️ Лицензия покрывает **только доработки Дмитрия**, перечисленные в разделе «Атрибуция».
Базовый каркас [Toxap/pem08](https://github.com/Toxap/pem08) опубликован **без лицензии** —
права на него автор этого репозитория не выдаёт и выдать не может; за условиями
использования каркаса обращайтесь к его правообладателю.
