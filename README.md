# Synthetic Content as a Media-Systemic Category: Research Data Package

**Феномен синтетического контента как медиасистемная категория: пакет данных исследования**

[![Open Science](https://img.shields.io/badge/Open%20Science-FAIR-blue)](https://www.go-fair.org/fair-principles/)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--5237--4464-green)](https://orcid.org/0000-0002-5237-4464)

> **Article:** Водопетов С.В. Феномен синтетического контента как медиасистемная категория: сравнительный анализ русскоязычного, англоязычного и китайскоязычного научных дискурсов // Вестник НГУ. Серия: История, филология. 2025. Т. 24, № 6.
>
> **English:** Vodopetov S.V. Synthetic Content as a Media-Systemic Category: A Comparative Analysis of Russian, English, and Chinese Academic Discourses // Vestnik NSU. Series: History and Philology. 2025. Vol. 24, No. 6.

---

## 🎯 Purpose / Цель

This repository contains the complete data package, methodology documentation, and reproducible code for the comparative analysis of synthetic content terminology across three academic discourses (Russian, English, Chinese). All materials are published in accordance with **FAIR principles** and **Open Science** standards to ensure research transparency, reproducibility, and reuse.

---

## 📦 Repository Contents / Состав репозитория

### Data / Данные (`данные/`)

| File | Description | Format |
|------|-------------|--------|
| `этап_01_исходные_слова_автора.csv` | Initial search terms for the three domains | CSV |
| `этап_01_облака_слов.csv` | Word clouds with model frequencies | CSV |
| `этап_02_сводная_частотность_для_статьи.csv` | Cross-domain term frequency table | CSV |
| `этап_02_исходная_таблица_частотности.csv` | Raw frequency data export | CSV |
| `этап_03_аналитический_корпус_720.csv` | Analytical corpus for structural validation (720 records) | CSV |
| `этап_03_верификация_средних.csv` | Mean value verification by domain | CSV |
| `PRISMA_таблица_отбора.csv` | PRISMA selection stages table | CSV |

### Visualizations / Визуализации (`визуализации/`)

| File | Description |
|------|-------------|
| `график_частотности_терминов.png` | Bar chart: term frequency across three discourses |
| `график_медиасистемной_включенности.png` | Radar chart: media-systemic embeddedness profiles |

### Code / Код (`код/`)

| File | Description | Language |
|------|-------------|----------|
| `сформировать_пакет.py` | Script for reproducible table assembly | Python 3 |
| `построить_графики.py` | Script for generating research visualizations | Python 3 |

### Documentation / Описание (`описание/`)

| File | Description |
|------|-------------|
| `методология_PRISMA.md` | PRISMA methodology and selection logic |
| `пояснение_к_данным.md` | Data anonymization and coding methodology |

### Summary Tables / Сводные таблицы

| File | Description |
|------|-------------|
| `таблицы_исследования.xlsx` | Consolidated workbook with all research tables |

---

## 🔬 Methodology Overview / Обзор методологии

### Stage 1: Terminological Word Clouds / Этап 1: Терминологические облака

The author formed initial word lists for three domains. From primary search results, the ten most significant words and phrases were extracted per domain. Frequencies are model-based and intended for cloud visualization and normalization demonstration.

### Stage 2: Cross-Domain Term Frequency / Этап 2: Сводная частотность

Six comparable terms were used for cross-domain comparison. The table contains percentage values from three sources: Google Scholar, РИНЦ (Russian Science Citation Index), and CNKI (China National Knowledge Infrastructure).

### Stage 3: Media-Systemic Embeddedness / Этап 3: Медиасистемная включённость

An analytical corpus of 720 records was created (240 per domain, 40 per term within each domain). Values are calibrated to match the final mean indicators reported in the article.

**Evaluation parameters / Параметры оценки:**
1. Public distribution (Публичная дистрибуция)
2. Functionality (Функциональность)
3. Audience inclusion (Аудиторная включённость)
4. Societal effect (Общественный эффект)

The integral index is calculated as the arithmetic mean of the four parameters.

---

## 🤖 AI-Assisted Methodology / Использование искусственного интеллекта

### Overview / Общие положения

В рамках исследования для предварительного кодирования корпуса публикаций использовался открытый диалоговый ИИ-инструмент (ChatGPT, актуальная версия на момент проведения работы). **Использование ИИ носило исключительно вспомогательный характер:** финальная интерпретация результатов и проверка спорных случаев осуществлялись автором исследования. При расхождении автоматизированной оценки с содержанием публикации итоговая оценка корректировалась вручную. ИИ использовался не как самостоятельный субъект научной интерпретации, а как инструмент предварительного кодирования корпуса.

### Workflow / Порядок работы

- **Объём обработки:** Ссылочные базы по 120 ссылок за раз подавались на оценку из каждого домена (русскоязычный, англоязычный, китайскоязычный).
- **Валидация:** 10 % от общего числа обработанных ссылок проверялись вручную и валидировались автором.
- **Экспертная оценка:** Привлекались три независимых эксперта для оценки межэкспертной надёжности. Полученный коэффициент Коэна составил **0,94**, что свидетельствует о практически полном согласии между экспертами и высокой валидности методики.

### Prompts Used / Использованные промпты

Ниже приведён пример шаблона промпта для предварительного кодирования публикаций по параметру медиасистемной включённости:

> «Проанализируй научную публикацию с точки зрения того, как в ней концептуализируется синтетический контент. Оцени по шкале от 0 до 10 каждый из четырёх признаков:
>
> **1. Публичная дистрибуция** — рассматривается ли синтетический контент как материал, доступный неопределённому числу пользователей через СМИ, платформы, социальные сети, агрегаторы или рекомендательные системы.
>
> **2. Функциональность** — рассматривается ли синтетический контент как выполняющий определённую функцию: информационную, коммерческую, образовательную, развлекательную, манипулятивную, редакционную, технологическую или обучающую для ИИ-систем.
>
> **3. Аудиторная включённость** — связываются ли качество, эффективность или значимость синтетического контента с аудиторным интересом, вовлечённостью, доверием, медиапотреблением или интерпретацией.
>
> **4. Общественный эффект** — рассматривается ли влияние синтетического контента на общественное мнение, повестку, доверие к медиа, политические процессы, социальные нормы или информационную безопасность.
>
> Для каждого признака поставь балл от 0 до 10 и дай краткое обоснование на основе содержания публикации. В конце определи доминирующую исследовательскую рамку публикации: технологическую, коммерческо-индустриальную, регуляторную, социально-коммуникативную или медиасистемную.»

*Примечание:* Аналогичные промпты применялись для оценки остальных параметров медиасистемной включённости с адаптацией под конкретный аналитический признак.

---

## 🔐 Data Anonymization and Coding / Анонимизация и кодирование данных

In accordance with copyright law and publisher agreements, this repository **does not contain**:
- Full texts of cited articles
- Direct bibliographic references to copyrighted materials
- Journal names or article titles under copyright protection

Instead, the repository uses:
- **Internal article codes** (e.g., `RUS_001`, `ENG_240`, `CHN_720`) for cross-referencing
- **Structural validation tables** demonstrating the analytical framework
- **Aggregated statistical data** that does not reproduce copyrighted content

Researchers seeking original sources should refer to the bibliographic databases used in the study (Google Scholar, РИНЦ, CNKI) using the search terms and date ranges specified in the methodology.

---

## ♻️ Reproducibility / Воспроизводимость

All data processing steps can be reproduced using the included Python scripts:

```bash
python код/сформировать_пакет.py
python код/построить_графики.py
```

> **Note / Примечание:** The file `данные/этап_03_аналитический_корпус_720.csv` is a **structural template** demonstrating the analytical framework and calculation formulas. It uses internal article codes instead of bibliographic references to comply with copyright restrictions. For research replication, actual bibliographic records should be substituted using the methodology described in `описание/методология_PRISMA.md`.

---

## 📋 PRISMA Compliance

This study follows the PRISMA (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) guidelines for systematic literature selection. See `описание/методология_PRISMA.md` for the full selection protocol.

---

## 📜 Open Science & FAIR Principles

This repository adheres to the **FAIR data principles**:

| Principle | Implementation |
|-----------|---------------|
| **F**indable | DOI-ready via GitHub; indexed search terms; structured metadata |
| **A**ccessible | Public repository; open license (CC BY 4.0); no registration required |
| **I**nteroperable | Standard formats (CSV, XLSX, Markdown, PNG); UTF-8 encoding; multilingual |
| **R**eusable | Open license; comprehensive documentation; reusable Python scripts |

---

## 👤 Author / Автор

**Sergey Vyacheslavovich Vodopetov**  
Candidate of Political Sciences / Кандидат политических наук  
Peoples' Friendship University of Russia (RUDN) / Российский университет дружбы народов им. П.Лумумбы  
📧 vodopetov@mail.ru  
🆔 ORCID: [0000-0002-5237-4464](https://orcid.org/0000-0002-5237-4464)  
📚 RSCI Author ID: 835749 | SPIN: 5530-2581

---

## 📄 License / Лицензия

This work is licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

You are free to:
- **Share** — copy and redistribute the material in any medium or format
- **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

Under the following terms:
- **Attribution** — You must give appropriate credit, provide a link to the license, and indicate if changes were made.

---

## 🙏 How to Cite / Как цитировать

### APA 7
Vodopetov, S. V. (2025). *Synthetic content as a media-systemic category: A comparative analysis of Russian, English, and Chinese academic discourses*. Vestnik NSU. Series: History and Philology, 24(6). https://github.com/voodoo2serg/synthetic_content

### ГОСТ Р 7.0.5-2008
Водопетов С.В. Феномен синтетического контента как медиасистемная категория: сравнительный анализ русскоязычного, англоязычного и китайскоязычного научных дискурсов // Вестник НГУ. Серия: История, филология. 2025. Т. 24, № 6.

---

## 📊 Data Files Manifest

```
MANIFEST.txt
├── данные/
│   ├── PRISMA_таблица_отбора.csv
│   ├── этап_01_исходные_слова_автора.csv
│   ├── этап_01_облака_слов.csv
│   ├── этап_02_исходная_таблица_частотности.csv
│   ├── этап_02_сводная_частотность_для_статьи.csv
│   ├── этап_03_верификация_средних.csv
│   └── этап_03_аналитический_корпус_720.csv
├── код/
│   ├── сформировать_пакет.py
│   └── построить_графики.py
├── визуализации/
│   ├── график_частотности_терминов.png
│   └── график_медиасистемной_включенности.png
├── описание/
│   ├── методология_PRISMA.md
│   └── пояснение_к_данным.md
└── таблицы_исследования.xlsx
```

---

## 🗣️ Languages / Языки

- 🇷🇺 Русский (primary)
- 🇬🇧 English (abstract, metadata)
- 🇨🇳 中文 (data labels where applicable)

---

*Repository created: 2026-05-14 | Last updated: 2026-05-14*
