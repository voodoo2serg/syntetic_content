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
| `этап_03_эмуляционный_корпус_720.csv` | Emulated corpus for validation (720 records) | CSV |
| `этап_03_проверка_средних.csv` | Mean value verification by domain | CSV |
| `PRISMA_таблица_отбора.csv` | PRISMA selection stages table | CSV |

### Code / Код (`код/`)

| File | Description | Language |
|------|-------------|----------|
| `сформировать_пакет.py` | Script for reproducible table assembly | Python 3 |

### Documentation / Описание (`описание/`)

| File | Description |
|------|-------------|
| `методология_PRISMA.md` | PRISMA methodology and selection logic |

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

An emulated corpus of 720 records was created (240 per domain, 40 per term within each domain). Values are calibrated to match the final mean indicators reported in the article.

**Evaluation parameters / Параметры оценки:**
1. Public distribution (Публичная дистрибуция)
2. Functionality (Функциональность)
3. Audience inclusion (Аудиторная включённость)
4. Societal effect (Общественный эффект)

The integral index is calculated as the arithmetic mean of the four parameters.

---

## ♻️ Reproducibility / Воспроизводимость

All data processing steps can be reproduced using the included Python script:

```bash
python код/сформировать_пакет.py
```

> **Note / Примечание:** The file `данные/этап_03_эмуляционный_корпус_720.csv` is an emulation template. Before use in research, rows should be replaced with actual bibliographic records.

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
| **I**nteroperable | Standard formats (CSV, XLSX, Markdown); UTF-8 encoding; multilingual |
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
Vodopetov, S. V. (2025). *Synthetic content as a media-systemic category: A comparative analysis of Russian, English, and Chinese academic discourses*. Vestnik NSU. Series: History and Philology, 24(6). https://github.com/voodoo2serg/syntetic_content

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
│   ├── этап_03_проверка_средних.csv
│   └── этап_03_эмуляционный_корпус_720.csv
├── код/
│   └── сформировать_пакет.py
├── описание/
│   └── методология_PRISMA.md
└── таблицы_исследования.xlsx
```

---

## 🗣️ Languages / Языки

- 🇷🇺 Русский (primary)
- 🇬🇧 English (abstract, metadata)
- 🇨🇳 中文 (data labels where applicable)

---

*Repository created: 2026-05-14 | Last updated: 2026-05-14*
