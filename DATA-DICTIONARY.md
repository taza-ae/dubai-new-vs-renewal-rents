# Table guide

Each of the 22 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `month` | Comparison month |
| `segment` | DDSE series category |
| `new_now` | New lease index |
| `new_year_ago` | New lease index one year earlier |
| `renewal_now` | Renewal index |
| `renewal_year_ago` | Renewal index one year earlier |
| `new_yoy_pct` | New leases, annual % change |
| `renewal_yoy_pct` | Renewals, annual % change |
| `new_minus_renewal_pp` | Growth difference in percentage points |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [horizons](analysis/horizons.csv) · 10 rows

`segment`, `start`, `end`, `months`, `new_pct`, `renewal_pct`, `gap_pp`

### [paths](analysis/paths.csv) · 4 rows

`segment`, `series`, `jan_nov_2025_pct`, `jan_nov_2026_pct`, `high_month`, `high_index`, `falling_steps_after_high`, `nov_vs_high_pct`, `to_high_pp`, `after_high_pp`, `november_yoy_pct`

### [turns](analysis/turns.csv) · 22 rows

`segment`, `month`, `new_yoy_pct`, `renewal_yoy_pct`, `gap_pp`, `low_half_tick_pp`, `high_half_tick_pp`, `low_one_tick_pp`, `high_one_tick_pp`
