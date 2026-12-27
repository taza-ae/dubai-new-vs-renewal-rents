<p align="center"><a href="https://taza.ae/research/studies/dubai-new-vs-renewal-rents/?utm_source=github&utm_medium=referral&utm_campaign=dubai-new-vs-renewal-rents&utm_content=cover"><img src="cover.jpg" alt="The new villa lease index reached 112.88 in April and fell to 110.47 by November 2026. A year earlier it stood at 110.45." width="100%"></a></p>

# Why Dubai’s new villa rent index ended a year almost flat

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669076.svg)](https://doi.org/10.5281/zenodo.25669076) &nbsp; **Jan – Nov 2026** · [Read the study on Taza](https://taza.ae/research/studies/dubai-new-vs-renewal-rents/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-new-vs-renewal-rents) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**Dubai’s index for new villa rents finished November 2026 almost exactly where it had been a year earlier. Between those two readings it climbed to an April high and then fell for seven months in a row.** The index for villa renewals kept climbing. It ended the year 6.46% higher, against just 0.02% for new leases.

There was a quieter version of the same turn in the category Dubai’s statistics office calls units. Its new-lease index fell every month after May. By November the renewal index was growing faster over every interval we tested, from one month to a year, in both segments.

[Monthly growth and rounding checks](analysis/turns.csv) · [Five time horizons](analysis/horizons.csv) · [Peaks and reversals](analysis/paths.csv) · [Calculation notes](analysis/README.md)

## The crossing came months earlier for villas

In January the annual growth rate for new unit leases was running 2.55 percentage points ahead of renewals. For villas that lead was already down to 0.20 points. The first month in this series when renewals grew faster was March for villas and July for units. Neither lead subsequently changed hands through November.

![Annual growth rates cross in March for villas and July for units. Renewal indices end November growing faster in both categories.](analysis/turns.svg)

| Month in 2026 | Units, new | Units, renewal | New less renewal, pp | Villas, new | Villas, renewal | New less renewal, pp |
|---|---:|---:|---:|---:|---:|---:|
| January | 8.95% | 6.40% | +2.55 | 6.89% | 6.70% | +0.20 |
| February | 8.91% | 6.28% | +2.63 | 6.61% | 6.59% | +0.02 |
| March | 8.70% | 6.16% | +2.54 | 6.38% | 6.65% | −0.27 |
| June | 6.85% | 5.97% | +0.88 | 5.14% | 6.84% | −1.71 |
| July | 5.87% | 5.90% | −0.04 | 4.58% | 6.72% | −2.14 |
| September | 3.96% | 5.53% | −1.57 | 2.18% | 6.76% | −4.58 |
| November | 1.69% | 4.71% | −3.01 | 0.02% | 6.46% | −6.44 |

Each rate compares a monthly index with its own reading a year earlier. The gaps use the rates before rounding, so the two visible percentages can differ from their displayed gap by a hundredth of a point.

## How seven declines can leave annual growth positive

In November 2025 the new villa index stood at 110.45. It reached 112.88 in April 2026, up 2.43 index points. By November it had given back 2.41 points to close at 110.47. Only two hundredths of an index point separated the two Novembers.

![Dubai’s index for new villa leases reaches 112.88 in April, then falls to 110.47 by November, just above the previous November’s 110.45.](analysis/villas.svg)

The arithmetic changes slightly when we express the move in percentages. The rise to April was 2.20% of the November 2025 level. The decline from April was 2.14% of the higher April level. To add the two legs, use a common base. Against November 2025 the rise contributed 2.20 percentage points and the subsequent decline took away 2.18.

| New leases | Nov 2025 index | High in Jan–Nov 2026 | Nov 2026 index | Decline from high | Annual change |
|---|---:|---:|---:|---:|---:|
| Units | 113.91 | 117.48 in May | 115.84 | −1.40% | +1.69% |
| Villas | 110.45 | 112.88 in April | 110.47 | −2.14% | +0.02% |

The two renewal indices reached their January–November highs in November itself. Their annual growth rates still slowed from January. This can happen when the readings a year earlier rise quickly too.

## The year behind the comparison

The new unit index climbed **7.34% from January to November 2025**. Over the same ten-month span in 2026 it rose just **0.19%**. A higher starting point for each successive annual comparison helped bring the annual rate down. In January the calculation divided 115.62 by 106.12. In November it divided 115.84 by 113.91. The numerator moved by 0.22 points while the denominator rose by 7.79.

| Index | Jan to Nov 2025 | Jan to Nov 2026 |
|---|---:|---:|
| Units, new | +7.34% | +0.19% |
| Units, renewals | +5.28% | +3.61% |
| Villas, new | +5.72% | −1.07% |
| Villas, renewals | +5.60% | +5.37% |

Villa renewals had the most similar paths by this measure. The change over those ten months differed by less than a quarter of a percentage point between years.

## Does the answer change with the starting month?

All five comparisons end in November 2026. Read across a row to compare the two kinds of lease over the same span. These are cumulative changes between monthly readings, with no annualisation.

| Starting month | Elapsed months | Units, new | Units, renewal | Villas, new | Villas, renewal |
|---|---:|---:|---:|---:|---:|
| October 2026 | 1 | −0.38% | +0.15% | −0.49% | +0.39% |
| August 2026 | 3 | −1.08% | +0.57% | −1.50% | +1.25% |
| May 2026 | 6 | −1.40% | +1.69% | −2.10% | +3.02% |
| January 2026 | 10 | +0.19% | +3.61% | −1.07% | +5.37% |
| November 2025 | 12 | +1.69% | +4.71% | +0.02% | +6.46% |

The direction of new-lease growth depends on the interval. The faster growth of renewals holds in all ten comparisons. They share an endpoint and many of the same months, so they tell us how a change of dates affects the result.

## How precisely can we date the turn?

The nearest calls came in February for villas and July for units. Allow all four index readings in a comparison to vary independently by 0.005 index points, the half-step associated with rounding to hundredths. Every one of the 22 annual gaps keeps its sign. Double the allowance to 0.01 points and those two months alone can switch sides. In that second test the first renewal lead could come as early as February for villas or as late as August for units.

This exercise tests numerical precision. Actual revisions could be larger or smaller. The [source inventory](https://github.com/taza-ae/dubai-official-indices/blob/b62835356dadf3fa8215a5c6a2e53d41ebbc6532/SOURCES.md) identifies the Dubai Data and Statistics Establishment’s Residential Rent Price Index, table 250159075 on [Dubai Data](https://data.dubai/), based on Ejari. Its base year is 2024 and the available monthly observations begin in January 2025. January 2026 is the first annual comparison here.

**Can a tenant use the 6.44-point difference as a saving from moving?** No. Each index tracks change in its own group. Even a large gap between growth rates leaves the two contract prices in dirhams unknown. The series cannot establish the permitted increase for a particular lease or predict the next reading.

## بالعربية

<p dir="rtl" lang="ar">ارتفع مؤشر إيجارات الفلل للعقود الجديدة في دبي بنسبة ٠٫٠٢٪ فقط بين نوفمبر ٢٠٢٥ ونوفمبر ٢٠٢٦، مقابل ٦٫٤٦٪ لعقود التجديد. وبلغ مؤشر العقود الجديدة ذروته في أبريل ثم تراجع سبعة أشهر متتالية، حتى اقترب من مستواه قبل عام.</p>

<p dir="rtl" lang="ar">تجاوز النمو السنوي لمؤشر التجديدات نمو مؤشر العقود الجديدة في مارس للفلل وفي يوليو للوحدات السكنية. وفي نوفمبر ظلّ نمو التجديدات أسرع في الفئتين عبر الفترات الخمس التي اختبرناها، من شهر واحد إلى سنة. ولا يكشف الفرق بين معدلات النمو عن فارق الإيجار بالدرهم لعقار بعينه.</p>

## The figures in brief

Dubai’s new villa rent index barely moved in the year to November 2026, up 0.02%. The renewal index rose 6.46% over the same twelve months.

For villas, the renewal growth rate first overtook the new-lease rate in March in this series. In the units series the order changed in July, when the rates were within 0.04 percentage points. By November, units showed 1.69% growth for new leases and 4.71% for renewals.

![How quickly are rents rising?. Annual growth of Dubai rent indices · November 2026, %](chart.png)


### Ten months versus twelve months

The lead for villa renewals rounded to 6.44 percentage points over both the ten and twelve months to November 2026. For units, the lead came to 3.42 points over ten months and 3.01 over twelve. Each comparison uses the cumulative change in the two rent indices over the same interval.

![Ten months versus twelve months](analysis/extra/chart.svg)

## Try it with your own selection

**[Track the crossover](https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/explore.html)**. When did growth for renewals move ahead of new contracts? Switch segments or months to compare the annual rates. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**Can I use the difference to calculate my renewal?**

No. A market growth comparison cannot establish a particular tenant’s renewal amount. The comparison tracks two index series covering different contracts.

**Why compare November with November?**

That fixes the calendar month and gives a twelve-month change. Month-to-month and peak-to-November comparisons answer separate questions. The paths file keeps these horizons distinct.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [horizons](analysis/horizons.csv) · 10 rows
- [paths](analysis/paths.csv) · 4 rows
- [turns](analysis/turns.csv) · 22 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

For each DDSE segment and contract type compute 100 × (current index ÷ same month one year earlier − 1). Subtract renewal growth from new-lease growth before rounding. Positive values mean new rents grew faster. The source starts in January 2025, so the first year-on-year observation is January 2026. Keep DDSE’s units and villas categories separate.

[Dubai Data portal](https://data.dubai/), table 250159075, DDSE Residential Rent Price Index (2024 = 100), based on Ejari. [Source inventory and retrieval method](https://github.com/taza-ae/dubai-official-indices/blob/main/SOURCES.md).

These are annual changes in separate indices. They cannot tell a tenant which contract costs less, what increase is permitted or what will happen next. The first crossover month is sensitive to small revisions.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/reproduce.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**The new villa lease index reached 112.88 in April and fell to 110.47 by November 2026. A year earlier it stood at 110.45.** This finding covers Jan – Nov 2026. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Chart](analysis/extra/chart.svg) · [Turns](analysis/turns.svg) · [Villas](analysis/villas.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/dubai-new-vs-renewal-rents.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **Dubai Open Data Licence**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza](https://taza.ae/), [Why Dubai’s new villa rent index ended a year almost flat](https://doi.org/10.5281/zenodo.25669076), Jan – Nov 2026. Data from Dubai Data and Statistics Establishment · Ejari rent index.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/dubai-new-vs-renewal-rents/embed.html" title="Dubai rent growth for new leases and renewals" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/dubai-new-vs-renewal-rents/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[How much does an extra bedroom cost in Dubai?](https://github.com/taza-ae/dubai-bedroom-rent-gap) · [Why a cheaper service charge can take more rent](https://github.com/taza-ae/dubai-service-charge-days)
