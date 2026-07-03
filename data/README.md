# data/ — материалы конкурентов

Сюда складываются скриншоты лендингов (PNG) и PDF-версии страниц конкурентов.
Файлы не публикуются в репозитории (см. `.gitignore`).

Собрать материалы автоматически:

```bash
./venv/bin/python scripts/collect_data.py
```

Список конкурентов задаётся в `scripts/collect_data.py` (для сбора файлов)
и в `backend/config.py` → `competitor_urls` (для онлайн-анализа через `/parse_competitors`).
