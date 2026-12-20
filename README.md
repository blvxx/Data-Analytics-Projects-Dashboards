# Data Analytics Projects & Dashboards

[![CI](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/workflows/ci.yml/badge.svg)](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/workflows/ci.yml) [![Real data refresh](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/workflows/run-real-data.yml/badge.svg)](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/workflows/run-real-data.yml) · [Опубликованные дашборды](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/)

> **Engineering context:** part of the [blvxx Independent Engineering lab](https://blvxx.github.io/portfolio/). This repository contains reproducible analytics projects, data pipelines, SQL/Python analysis and dashboard evidence.


**Focus:** reproducible analytics · data provenance · SQL / Python · business metrics · dashboards
**Stack:** Python · SQL · pandas · DuckDB · Plotly

[Открыть опубликованные интерактивные дашборды](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/) · [Посмотреть исходный код и ETL](https://github.com/blvxx/Data-Analytics-Projects-Dashboards)

Портфолио из пяти аналитических кейсов. Три проекта — воспроизводимые pipeline на открытых реальных данных; ещё два — самостоятельные кейсы по Customer Retention и Subscription Revenue. Материалы показывают сбор и очистку данных, SQL/Python-анализ, бизнес-метрики, проверки качества и ограничения.

<!-- PROFILE_CARD_START -->
<!-- Approved original 400x400 visual card. Add at assets/profile-card.webp without cropping or resizing. -->
<!-- PROFILE_CARD_END -->

## Что можно проверить за несколько минут

- **Marketing Analytics:** 12 330 исследовательских сессий, 1 908 покупок, конверсия 15,47%; сегментация и статистическая проверка различий.
- **E-commerce Analytics:** 1 067 371 исходная строка транзакций; очистка, возвраты, RFM и когортный анализ.
- **CIS Macro Analytics:** 6 стран × 25 лет; загрузка через World Bank API, обработка пропусков и сравнение временных рядов.
- **Customer Retention & Sales Analytics:** публичный UCI Online Retail, возвраты, RFM, повторные покупки и когортное удержание.
- **Subscription Revenue & Retention Analytics:** синтетическая модель подписок с MRR/ARR, revenue bridge, churn, expansion и PostgreSQL quality checks.

> Это самостоятельные кейсы на открытых данных, а не коммерческие проекты. Исторические и методологические ограничения приведены ниже; выводы не подменяют измерение реального эффекта для бизнеса.

> Все выводы должны быть заново рассчитаны из исходных данных при запуске. Числа в примерах не подменяют фактические результаты. Датасеты не хранятся в Git: загрузка выполняется из первоисточников.

## Проекты

| Проект | Бизнес-вопрос | Данные | Основные методы |
|---|---|---|---|
| [01. Marketing Analytics](./projects/01_marketing_analytics/) | Какие характеристики сессии связаны с покупкой и где отличаются конверсии? | UCI Online Shoppers Purchasing Intention, 12 330 реальных сессий | очистка, conversion rate, сегментация, χ², Cramér's V, SQL |
| [02. E-commerce Analytics](./projects/02_ecommerce_analytics/) | Как меняются продажи, клиентская база, повторные покупки и когорты? | UCI Online Retail II, 1 067 371 строк транзакций | ETL, data quality, RFM, когортный анализ, SQL/DuckDB |
| [03. CIS Macro Analytics](./projects/03_cis_macro_analytics/) | Как менялись цифровое развитие и экономические показатели стран СНГ? | World Bank Indicators API, временные ряды по странам и годам | API ingestion, обработка пропусков, сравнение трендов, корреляции |
| [04. Customer Retention & Sales Analytics](./projects/customer-retention-analytics/) | Как меняются net sales, повторные покупки, RFM-сегменты и удержание? | UCI Online Retail; агрегированные публичные результаты, тестовая fixture синтетическая | очистка транзакций, возвраты, pandas, SQLite, RFM, cohorts |
| [05. Subscription Revenue & Retention Analytics](./projects/subscription-revenue-analytics/) | Как формируются MRR/ARR и как согласуются new, expansion, contraction и churn? | Синтетические подписки: 30 клиентов, 3 тарифа, 43 события | PostgreSQL, event-state reconstruction, window functions, cohorts, DQ checks |

## Быстрый старт

Требуется Python 3.11+.

1. Создать виртуальное окружение и установить зависимости:

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

   На Windows PowerShell: .venv\Scripts\Activate.ps1

2. Запустить интересующий проект:

    python projects/01_marketing_analytics/run.py
    python projects/02_ecommerce_analytics/run.py
    python projects/03_cis_macro_analytics/run.py

   Дополнительные проекты имеют собственные зависимости и инструкции:

    cd projects/customer-retention-analytics
    pip install -e ".[dev]"
    python scripts/download_data.py
    python scripts/build_public_report.py
    pytest

   Для Subscription Revenue см. [README проекта](./projects/subscription-revenue-analytics/) и `docker-compose.yml` внутри его каталога.

3. Запустить проверки:

    pytest -q

Каждый pipeline загружает источник, сохраняет неизменённую копию в локальном каталоге data/raw, формирует очищенные таблицы, CSV-отчёты, DuckDB-файл, отчёт с выводами и интерактивный HTML-дашборд в каталоге outputs соответствующего проекта. Каталоги data и outputs не коммитятся. Для больших запусков и повторяемой среды используется Docker Compose.

## Запуск через Docker Compose

Требуется Docker Desktop / Docker Engine с Docker Compose v2.

    docker compose run --build --rm tests
    docker compose run --build --rm marketing
    docker compose run --build --rm ecommerce
    docker compose run --build --rm macro

Или через Makefile:

    make docker-test
    make docker-marketing
    make docker-ecommerce
    make docker-macro

Исходные данные и результаты сохраняются в каталогах каждого проекта, чтобы их можно было повторно использовать и изучать вне контейнера. Локальные данные лежат под игнорируемыми Git-путями и не отправляются в репозиторий.

## Структура

    projects/
      01_marketing_analytics/
        pipeline.py
        run.py
        sql/queries.sql
        tests/test_pipeline.py
      02_ecommerce_analytics/
        pipeline.py
        run.py
        sql/queries.sql
        tests/test_pipeline.py
      03_cis_macro_analytics/
        pipeline.py
        run.py
        sql/queries.sql
        tests/test_pipeline.py
      customer-retention-analytics/   # UCI retail, RFM and cohort analysis
      subscription-revenue-analytics/ # PostgreSQL MRR/ARR and retention model

## Дополнительные кейсы и ограничения

Первые три проекта содержат воспроизводимые pipeline на открытых данных. Customer Retention использует открытый набор UCI Online Retail для локального анализа; в Git опубликованы только агрегированные результаты и маленькая синтетическая fixture. Subscription Revenue использует полностью синтетические записи и не является рыночным бенчмарком.

- [Customer Retention](./projects/customer-retention-analytics/) — HTML-страница, анализ, SQL и privacy-safe aggregates.
- [Subscription Revenue](./projects/subscription-revenue-analytics/) — визуальный кейс и PostgreSQL-модели с отдельным CI.

## Источники и лицензии

- UCI Online Shoppers Purchasing Intention: https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset — CC BY 4.0. Citation: Sakar & Kastro (2018), DOI 10.24432/C5F88Q.
- UCI Online Retail II: https://archive.ics.uci.edu/dataset/502/online+retail+ii — CC BY 4.0. Citation: Chen (2012), DOI 10.24432/C5CG6D.
- World Bank Indicators API: https://datahelpdesk.worldbank.org/knowledgebase/articles/889392 — для собственных наборов данных Всемирного банка обычно применяется CC BY 4.0; отдельные источники могут иметь другие условия. Проверяйте метаданные конкретного набора. Общие условия: https://datacatalog.worldbank.org/public-licenses.

## Методологические принципы

- Сохранять исходные данные отдельно и не перезаписывать их очищенной версией.
- Не удалять выбросы автоматически: сначала измерить, описать и объяснить решение.
- Не заполнять пропуски без методологического основания. В макроданных пропуски сохраняются и показываются в отчёте.
- Разделять наблюдаемую ассоциацию и причинно-следственную связь.
- Для транзакций отдельно учитывать отмены и возвраты; не считать их обычными продажами.
- Для когорт использовать уникальных клиентов и явно определённую дату первой покупки.
- Не публиковать персональные данные. В этих проектах используются обезличенные исследовательские данные и агрегированные публичные показатели.

## Ограничения портфолио

Это самостоятельные аналитические кейсы на открытых данных, а не коммерческие проекты и не результаты для реальных заказчиков. Датасет онлайн-магазина исторический (2009–2011), поэтому он подходит для демонстрации методов, но не для выводов о современном e-commerce. Данные о веб-сессиях опубликованы в исследовательских целях и не содержат рекламных расходов, поэтому ROAS, CAC и инкрементальный эффект каналов рассчитать нельзя. World Bank API обновляется и может пересматривать исторические значения; время выгрузки фиксируется в metadata.

## Middle-readiness audit

[Открыть подробный аудит готовности портфолио](./docs/middle-readiness-audit.md) — источники и лицензии, результаты полных запусков, data quality, SQL/Python reconciliation, Docker/CI, публичные дашборды и ограничения. Оценка отражает полноту технического портфолио, а не подтверждает коммерческий стаж Middle-аналитика.

## Проверенный запуск на реальных данных

**Последний подтверждённый полный запуск на реальных источниках: 17 декабря 2026 года.** Все три pipeline были заново выполнены в Docker на первоисточниках; проверки объёма данных, качества и SQL/Python-сверки прошли. Сборка сайта, manifest freshness и публикация GitHub Pages также завершились успешно.

| Проект | Фактический результат |
|---|---|
| Marketing Analytics | 12 330 сессий, 1 908 покупок, конверсия 15,47%; SQL/DuckDB и pandas сверены |
| E-commerce Analytics | 1 067 371 исходная строка, 1 044 415 строк продаж, 41 938 счетов, 5 881 идентифицированный клиент; валовая выручка £20 972 594,57; повторные клиенты 72,35%; SQL/Python сверка прошла |
| CIS Macro Analytics | 600 записей API, 150 строк полной панели (6 стран × 25 лет), 14 пропусков, 0 дубликатов ключей; SQL/Python сверка прошла |

**Важные оговорки:** маркетинговая конверсия относится к исследовательским сессиям и не является ROAS/ROI. E-commerce набор исторический (2009–2011), валовая выручка исключает отмены и отрицательные количества, а клиентская аналитика использует только строки с Customer ID. Макроданные — агрегаты World Bank; ВВП на душу населения в текущих USD не является реальным экономическим ростом, а корреляции не доказывают причинность.

- [Последний полный Docker-запуск, валидация и публикация GitHub Pages — 17.12.2026](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/runs/50058871577)
- [CI: unit-тесты, компиляция и Docker-проверки — current main, 35 JUnit test cases](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/runs/50516437586)

CI проверяет 35 pytest-тестов, синтаксис Python и повторно выполняет те же 35 тестов внутри Docker Compose; отдельный workflow запускает все три ETL внутри Docker, загружает полные исходники, проверяет ожидаемый объём и SQL/Python reconciliation, собирает интерактивные HTML-дашборды. В публичный артефакт входят только агрегированные результаты и визуализации, не построчные сессии и не клиентские ID.

## Лицензия

Код репозитория распространяется по MIT License. Лицензии исходных наборов данных отличаются и указаны выше; лицензия кода не заменяет лицензию данных.


## Опубликованные проекты и страницы

Статический сайт собирается из пяти аналитических кейсов. Первые три проекта публикуют интерактивные HTML-дашборды из воспроизводимых pipeline; Customer Retention и Subscription Revenue публикуют отдельные страницы кейсов с методологией и ограничениями.

- [Главная страница — Data Analytics Projects & Dashboards](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/)
- [Манифест последней сборки, Git SHA и источников данных](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/data-refresh.json)
- [01. Marketing Analytics — конверсия и поведение посетителей](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/01_marketing_analytics/dashboard.html)
- [02. E-commerce Analytics — продажи, RFM и когорты](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/02_ecommerce_analytics/dashboard.html)
- [03. CIS Macro Analytics — макроэкономические показатели стран СНГ](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/03_cis_macro_analytics/dashboard.html)
- [04. Customer Retention & Sales Analytics](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/customer-retention-analytics/)
- [05. Subscription Revenue & Retention Analytics](https://blvxx.github.io/Data-Analytics-Projects-Dashboards/subscription-revenue-analytics/)

[Единый workflow полной загрузки, проверки и публикации](https://github.com/blvxx/Data-Analytics-Projects-Dashboards/actions/workflows/run-real-data.yml). Он запускается после изменений pipeline и по ежемесячному расписанию; публикация выполняется только после проверок объёма источников, качества и SQL/Python-сверки. Из Customer Retention публикуются только агрегированные результаты; исходные строки клиентов в Pages artifact не включаются. Subscription Revenue использует полностью синтетические записи и не является рыночным бенчмарком.

## Смежный инженерный кейс: Data Quality и ETL QA

Дополняющий проект по тестированию слоёв хранилища PostgreSQL, оркестрации Airflow, сверке source-to-target, повторным запускам и DQ-проверкам: [DWH Data Quality & ETL Testing Platform](https://github.com/blvxx/qa-engineering-labs/tree/main/dwh-data-quality-testing). Это отдельная инженерная лаборатория на синтетических данных, а не один из трёх аналитических проектов на открытых данных выше.


## Дополнительные инженерные гарантии

- Публичная сборка Customer Retention публикует только именованный allowlist агрегатных CSV/JSON/Markdown-файлов; неизвестные и устаревшие файлы не копируются.
- Загрузчик UCI проверяет ZIP/XLSX целостность и выполняет атомарную замену файла.
- World Bank ingestion проверяет схему наблюдений и пагинацию, закрывая HTTP-сессию и при ошибочных ответах.
- Неприменимые статистические тесты сериализуются как JSON `null`, а не нестандартное значение `NaN`.
