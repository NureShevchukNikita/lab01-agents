# lab01-agents — AI-агенти для моделі архітектури C4


Лабораторна робота №1 (Нікіта Шевчук, група ПЗПІ-23-1, ХНУРЕ).
Репозиторій містить дві реалізації навчального агента для моделі архітектури ПЗ **C4** (`system-context`, `container`, `component`, `code`, `person`, `software-system`) зі спільним середовищем інструментів:

- **`manual-agent/`** — власна реалізація циклу агента (`agent/`, `main.py`, `baseline.py`, `tests/`, `traces/`), ліміт `MAX_STEPS = 8`, підтримка `--mode agent` і `--mode oneshot`.
- **`adk-agent/`** — реалізація на **Google ADK 2.17.1** (`agents-cli v1.18.1`) з `app/agent.py`, копією `app/environment.py`, `app/fast_api_app.py` та інтеграційними тестами.

## Стек і технічні особливості

- **Середовище:** WSL 2 (Ubuntu), Python `3.12.16`, `uv`, `pytest 9.2.0`.
- **Модель:** `gemini-3.5-flash-lite` (перемкнуто з `gemini-3.8-flash` і `gemini-3.6-flash` через помилки `503 UNAVAILABLE` і затримки `117.90 с` на `oneshot` та `256.13 с` на 5-кроковому `manual-agent`).
- **Адаптація `adk-agent` для локального запуску з `GEMINI_API_KEY`:**
  - `app/fast_api_app.py`: `otel_to_cloud = os.getenv("OTEL_TO_CLOUD", "false").lower() == "true"` (за замовчуванням вимкнено експорт телеметрії в GCP без ADC).
  - `pyproject.toml`: додано `RUF001` до `[tool.ruff.lint] ignore` через україномовні рядки в `app/environment.py`.

## Запуск і тести

### `manual-agent`
```bash
cd manual-agent
uv run pytest -v
uv run python main.py "Поясни рівні System Context і Container та для якої аудиторії призначений кожен"
uv run python main.py "Поясни рівні System Context і Container та для якої аудиторії призначений кожен" --mode oneshot

```

Результат тестів: `15 passed in 0.45s`.

### `adk-agent`

```bash
cd adk-agent
agents-cli playground
agents-cli run "Що таке рівень Component у моделі C4 і для кого він призначений?"
set -a && source .env && set +a
agents-cli lint && uv run pytest tests/unit tests/integration -v

```

Результат: `ruff check`, `ruff format --check` (13 файлів), `codespell`, `ty check` — без помилок; тести — `5 passed, 2 warnings in 10.20s` (попередження `DeprecationWarning` походять із зовнішніх бібліотек `a2a-sdk` і `google-genai`/`aiohttp`).

## Підсумок експерименту (запити A–E, 15/15)

| Система | Сума / сер. LLM | Сума / сер. дій | Сер. час, с | Обґрунтованість (A–D) |
| --- | --- | --- | --- | --- |
| `oneshot` | 5 (1.0) | 0 (0.0) | 5.72 | 0/4 (на D галюцинація: Deployment названо «Рівнем 4») |
| `manual-agent` | 10 (2.0) | 5 (1.0) | 3.11 | 2/4 (на C пропущено інструменти, на D проігноровано `NOT_FOUND`) |
| `adk-agent` | 9 (1.8) | 10 (2.0) | 4.85 | 3/4 повністю + 1 частково (`NOT_FOUND` визнано, 4 рівні з пам’яті) |

Ключові файли трасування `manual-agent/traces/`: `trace_20261220_151130.json` (демо 5 кроків), `trace_20261220_151645.json` (`MAX_STEPS=2`), `trace_20261220_151715.json` (`Deployment` `NOT_FOUND`), `trace_20261220_155334.json` (A), `trace_20261220_155342.json` (B), `trace_20261220_155626.json` (C), `trace_20261220_155350.json` (D), `trace_20261220_155353.json` (E).

## Безпека

Файли `.env` не відстежуються в Git (виключені через `.gitignore`); як шаблон змінних використовуються `.env.example`.
