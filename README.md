# 2026 Commercial Nail Dust Collector Benchmark Dataset (CC BY 4.0)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Dataset Format: CSV](https://img.shields.io/badge/Format-CSV%20%2F%20Frictionless-blue.svg)](data/oatform-2026-nail-collector-benchmark.csv)
[![Last Verified: 2026-12-29](https://img.shields.io/badge/OEM%20Specs%20Verified-2026--12--29-green.svg)](https://oatform.com/research/2026-nail-dust-noise-filter-benchmark/)

Open commercial hardware specification, filter dimension, acoustic class, and 3-year consumable total cost of ownership (TCO) dataset covering **19 commercial nail dust collector models** across North America, the UK, Europe, and Australia/New Zealand.

Published under **Creative Commons Attribution 4.0 (CC BY 4.0)** by **OATFORM Studio Hardware** to support salon owners, cosmetology school directors, commercial fit-out architects, occupational hygiene researchers, and beauty trade journalists.

- **Full Interactive Study & Methodology**: [https://oatform.com/research/2026-nail-dust-noise-filter-benchmark/](https://oatform.com/research/2026-nail-dust-noise-filter-benchmark/)
- **Interactive Filter Size & 3-Year Cost Finder (Free, Zero Login)**: [https://oatform.com/tools/nail-dust-collector-filter-finder/](https://oatform.com/tools/nail-dust-collector-filter-finder/) *(Embed widget: `https://oatform.com/embed/filter-finder/`)*
- **Manicure Desk & Flush Cut-Out Compatibility Checker**: [https://oatform.com/tools/manicure-desk-compatibility-checker/](https://oatform.com/tools/manicure-desk-compatibility-checker/) *(Embed widget: `https://oatform.com/embed/desk-checker/`)*
- **Multi-Chair Salon Ventilation CFM & Acoustic dBA Calculator**: [https://oatform.com/tools/salon-ventilation-noise-calculator/](https://oatform.com/tools/salon-ventilation-noise-calculator/) *(Embed widget: `https://oatform.com/embed/ventilation-calculator/`)*
- **Solo Nail Suite Year-1 Startup Cost & Payback Estimator**: [https://oatform.com/tools/nail-suite-startup-cost-calculator/](https://oatform.com/tools/nail-suite-startup-cost-calculator/) *(Embed widget: `https://oatform.com/embed/startup-cost-calculator/`)*
- **Universal Millimeter Filter Size Measurement Chart (170–255 mm)**: [https://oatform.com/guides/nail-dust-collector-filter-size-chart/](https://oatform.com/guides/nail-dust-collector-filter-size-chart/)
- **Printable Commercial Architect & Millwork Spec Sheet**: [https://oatform.com/spec-sheet/](https://oatform.com/spec-sheet/)
- **Cosmetology & Nail School Clinic Procurement Guide (15–60 Stations)**: [https://oatform.com/guides/cosmetology-school-nail-equipment-procurement-guide/](https://oatform.com/guides/cosmetology-school-nail-equipment-procurement-guide/)
- **28-Term Salon Ventilation & EN 1822 H13 Engineering Glossary**: [https://oatform.com/glossary/](https://oatform.com/glossary/)

---

## Dataset Scope & Transparency Standard

Every row in [`data/oatform-2026-nail-collector-benchmark.csv`](data/oatform-2026-nail-collector-benchmark.csv) explicitly separates **OEM-published hardware/filter specifications** from **modeled 3-year salon workload estimates** via the `evidence_type`, `source_checked_at`, and `tco_model_notes` columns:

| `evidence_type` | Definition |
|---|---|
| `manufacturer_published` | Published directly by OATFORM Studio Hardware with full 50 cm loaded test protocol, millimeter tolerances, and itemized pack pricing (`source_checked_at = 2026-12-29`). |
| `modeled_estimate` | Competitor hardware specifications, filter formats, washability rules, and pack prices cross-checked against official OEM product pages (`source_checked_at = 2026-12-29`), combined with a uniform **1,250 clients/year** commercial workload model (25 clients/week × 50 weeks) to allow transparent apples-to-apples 3-year consumable comparisons. |

### Key Verified OEM Findings (Revision `2026-12-29`)
- **Aprés Dust Collector 2**: OEM filter page explicitly states *"Do NOT wash filters"* and retails 2-packs at `$20` (`$10`/filter; `179.5 × 179.5 × 9 mm`, `~$30–$40/yr` dry replacement). Very low consumable cost, paired with a `24W` lightweight desktop motor.
- **Kiara Sky Beyond Pro**: Two-layer OEM system combining a `$22` reusable HEPA-certified inner filter (6–12 mo cycle) with separately sold disposable outer filter pads (`$8.99 / 70-pack` ≈ `$0.13/client`), modeling to `~$170–$220/yr` under full-time salon volume.
- **4BLANC Alizé & Maéstro**: Official 4BLANC specifications list **HEPA-11** (Alizé, `$23.99` direct OEM filter before shipping) and **HEPA-12** (Maéstro, `$32.99` direct OEM filter before shipping) — distinct from EN 1822 Grade H13.
- **Valentino Beauty Pure**: Separated into **Gen 5** (OEM 5-pack `$53.99` = `$10.80/filter`, `7.9 × 5.5 × 0.8 in`) and **Flush Mount XL / Gen 4** (OEM 12-pack `$105.00` = `$8.75/pad`, `6 × 8 in`), where full-book weekly cadence produces `$438–$540/yr` in consumable spend.
- **SheMax Style Pro / XS**: Official US store multi-packs (`$27.99` single; `$279.90 / 10-pack` = `$28/filter`) on a 2-month heavy-duty salon cadence (`$168/yr` direct US rate before shipping; up to `$204/yr` via regional resellers).
- **ÜLKA Catalog Models (Premium 2.0 / X2F / Bee)**: Official ÜLKA catalog includes washable synthetic HEPA filter models (verify SKU and air-dry 100% if rinsed), distinct from electret melt-blown EN 1822 H13 media (such as OATFORM S90) which must never be washed with water.
- **Regulatory Scope Note**: Point-of-generation HEPA dust collectors capture solid acrylic, gel, BIAB, and keratin filing dust at the breathing zone and reduce flammable PMMA buildup inside HVAC ducts. They **do not** replace exterior-vented chemical vapor exhaust required under IMC Section 502.20 (`≥ 50 CFM/station`), New York 19 NYCRR Part 160, Florida Building Code Mechanical, California Title 24, or UK HSE COSHH SR13.

---

## Schema Dictionary (17 Columns)

| Column | Type | Description |
|---|---|---|
| `model_id` | string | Stable lowercase slug identifier for the collector configuration |
| `brand_and_model` | string | Manufacturer brand and commercial model name |
| `architecture_class` | string | Form factor (tabletop corded, cordless Li-Ion, flush built-in, overhead arm) |
| `motor_power_and_type` | string | Motor wattage, drive type (3-phase BLDC, AC centrifugal, axial), and static pressure where published |
| `filtration_grade_and_seal` | string | Published filtration class (EN 1822 H13, HEPA-11/12, MERV 8 pad, pleated tray) and perimeter seal type |
| `filter_format_mm` | string | Filter cartridge/pad millimeter or inch geometry and format |
| `washability_protocol` | string | OEM cleaning/maintenance rule (dry-only vs. washable synthetic media) |
| `loaded_50cm_noise_class_dba` | string | Published or bench acoustic class at ~50 cm operator distance |
| `chassis_dimensions_mm` | string | External desktop footprint or flush flange dimensions in millimeters |
| `hardware_price_usd` | number | Representative USD retail or commercial tier unit price (snapshot as of `source_checked_at`) |
| `unit_filter_price_usd` | number | Representative per-cartridge or per-pad USD replacement price before shipping |
| `annual_filter_usd_25_clients_wk` | number | Modeled ongoing annual consumable spend at 25 clients/wk × 50 wks (1,250 clients/yr) |
| `three_year_filter_only_usd_25_clients_wk` | number | Modeled 36-month net consumable spend (accounting for included starter filters where noted) |
| `three_year_total_tco_usd_25_clients_wk` | number | `hardware_price_usd + three_year_filter_only_usd_25_clients_wk` |
| `evidence_type` | string | `manufacturer_published` or `modeled_estimate` |
| `source_checked_at` | date | ISO-8601 date (`YYYY-MM-DD`) when OEM specifications and pricing were last verified |
| `tco_model_notes` | string | Explicit pack pricing, starter inclusions, cadence assumptions, and edge-case ranges |

---

## Reproducible Validation

Verify schema integrity, numeric fields, and TCO consistency locally using Python 3.9+ (standard library only):

```bash
python3 scripts/validate_dataset.py
```

---

## Citation (CC BY 4.0)

You are free to share, cite, visualize, and adapt this dataset with attribution to **OATFORM Studio Hardware**:

```text
OATFORM Studio Hardware (2026). 2026 Commercial Nail Dust Collector Benchmark Dataset:
OEM Specifications, Filter Dimensions & 3-Year Consumable TCO (Version 2026.12) [Dataset].
https://oatform.com/research/2026-nail-dust-noise-filter-benchmark/
```

For corrections, manufacturer specification updates, or commercial submittal documentation, contact **pr@oatform.com** or **studio@oatform.com**.
