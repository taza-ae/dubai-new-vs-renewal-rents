[![Which rent index is rising faster for units and villas?](cover.jpg)](https://taza.ae/)

# Dubai rent growth for new leases and renewals

**Dubai’s new villa rent index barely moved in the year to November 2026, up 0.02%. The renewal index rose 6.46% over the same twelve months.**

For villas, the renewal growth rate first overtook the new-lease rate in March in this series. In the units series the order changed in July, when the rates were within 0.04 percentage points. By November, units showed 1.69% growth for new leases and 4.71% for renewals.

[Download CSV](https://raw.githubusercontent.com/taza-ae/dubai-new-vs-renewal-rents/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/dubai-new-vs-renewal-rents/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![How quickly are rents rising?. Annual growth of Dubai rent indices · November 2026, %. Separate index movements cannot establish a price gap in AED.](chart.png)

> These are annual changes in separate indices. They cannot tell a tenant which contract costs less, what increase is permitted or what will happen next. The first crossover month is sensitive to small revisions.

## بالعربية

<p dir="rtl" lang="ar">في نوفمبر ٢٠٢٦ ارتفع مؤشر إيجارات الفلل للعقود الجديدة بنحو ٠٫٠٢٪ سنوياً، مقابل ٦٫٤٦٪ للتجديدات. المقارنة لمعدلات النمو.</p>

## Method

**Jan – Nov 2026 · 22 rows**

For each DDSE segment and contract type compute 100 × (current index ÷ same month one year earlier − 1). Subtract renewal growth from new-lease growth before rounding. Positive values mean new rents grew faster. The source starts in January 2025, so the first year-on-year observation is January 2026. Keep DDSE’s units and villas categories separate.

[Dubai Data portal](https://data.dubai/), table 250159075, DDSE Residential Rent Price Index (2024 = 100), based on Ejari. [Source inventory and retrieval method](https://github.com/taza-ae/dubai-official-indices/blob/main/SOURCES.md).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/embed.html) · [Standalone HTML](embed.html)

Tables and adapted public data retain the [Dubai Open Data Licence](https://data.dubai/). The download licence is on the original dataset page. Credit the original publishers and link to the source where practicable. Do not sell the original information itself. No additional licence terms apply to those data. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [Dubai rent growth for new leases and renewals](https://github.com/taza-ae/dubai-new-vs-renewal-rents) · Dubai Data and Statistics Establishment · Ejari rent index

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/embed.html" title="Dubai rent growth for new leases and renewals" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/dubai-new-vs-renewal-rents/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-new-vs-renewal-rents/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
