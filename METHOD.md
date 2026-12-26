# Why Dubai’s new villa rent index ended a year almost flat

Jan – Nov 2026 · Taza

## Main sample

For each DDSE segment and contract type compute 100 × (current index ÷ same month one year earlier − 1). Subtract renewal growth from new-lease growth before rounding. Positive values mean new rents grew faster. The source starts in January 2025, so the first year-on-year observation is January 2026. Keep DDSE’s units and villas categories separate.

[Dubai Data portal](https://data.dubai/), table 250159075, DDSE Residential Rent Price Index (2024 = 100), based on Ejari. [Source inventory and retrieval method](https://github.com/taza-ae/dubai-official-indices/blob/main/SOURCES.md).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

These are annual changes in separate indices. They cannot tell a tenant which contract costs less, what increase is permitted or what will happen next. The first crossover month is sensitive to small revisions.

Can I use the difference to calculate my renewal?

No. A market growth comparison cannot establish a particular tenant’s renewal amount. The comparison tracks two index series covering different contracts.

## Detailed checks

Reading four index series · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
