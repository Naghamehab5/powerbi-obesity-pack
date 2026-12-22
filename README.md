# Power BI pack: obesity and lifestyle dashboard

A build kit for a three-page Power BI report on the UCI obesity survey. The data is
cleaned and typed, the measures are written and commented, the layout is planned page
by page, and the Excel workbook covers the same questions without Power BI.

There is no `.pbix` in this repository. The pack is the material a report is built
from, not an exported report, and it should be read that way.

## What is in the pack

```
powerbi-obesity-pack/
  README.md                     this file
  data/
    obesity_clean.csv           the table Power BI loads (2,111 rows, 23 columns)
    prep_powerbi_data.py        regenerates it from the raw file
    obesity_dictionary.md       every column, and three traps in the data
    raw/obesity_raw.csv         the original UCI file, untouched
  dax/Obesity_Measures.dax      every measure, commented
  powerquery/obesity_load.pq    the M script, for a repeatable load
  excel/obesity_explorer.xlsx   the data as an Excel Table, a formula summary,
                                a values summary, a pivot, and the M script
  docs/
    layout_page1.png            target layout, page 1
    layout_page2.png            target layout, page 2
    layout_page3.png            target layout, page 3
```

## The data

UCI Machine Learning Repository, dataset 544, "Estimation of obesity levels based on
eating habits and physical condition": <https://archive.ics.uci.edu/dataset/544/>
Licence **CC BY 4.0**. 2,111 respondents, 16 survey answers plus height, weight and a
seven-class label.

The 2,111-row public original is the version used here, because it carries a clear
licence and a stable URL. A larger 20,758-row Kaggle release of the same survey exists
and would load with the same column names; `data/prep_powerbi_data.py` regenerates the
clean table from whichever raw file sits in `data/raw/`. The DAX, the layout and the
report are the same either way.

## What the report ends up saying

These are the numbers a report built from this pack shows, and the values to check a
build against:

| | |
|---|---|
| Respondents | 2,111 |
| Average BMI | 29.7 |
| Obese by BMI (30+) | 46.2% |
| Obese with family history | 56.0% |
| Obese without family history | 2.1% |
| Obese eating high-calorie food often | 51.1% |
| Obese not eating high-calorie food often | 9.0% |
| Obese at exercise level 0 | 53.6% |
| Obese at exercise level 3 | 21.0% |
| Obese among people who walk | 5.4% |
| Obese among car users | 45.3% |

The story: family history and diet separate the population far more than anything
else in the survey, and exercise shows a clean ordered gradient. Gender does not: 46.3%
of women and 46.1% of men are obese, which is worth putting on the page precisely
because people expect otherwise.

## The Excel side

`excel/obesity_explorer.xlsx` answers the same questions without Power BI:

- **Data** - the clean table as a real Excel Table called `ObesityData`, so every
  formula and pivot can refer to names instead of ranges.
- **Summary (formulas)** - `COUNTIFS`, `SUMIFS` and `AVERAGEIFS` by obesity level and
  by group, live and recalculating.
- **Summary (values)** - the same numbers written as values, so the workbook reads
  correctly even before Excel recalculates.
- **Pivot layout** - the same summary as a pivot table, with the field layout and the two
  sorting traps listed on the sheet.
- **Power Query** - how the CSV loads repeatably, with the M script beside it.
- **About** - the source, the licence and the shape of the Data sheet.

## Notes

- Power BI Desktop is Windows only. Power BI Service (app.powerbi.com) can build the
  same report in a browser, but its menus and its PDF export differ from the desktop.
- The layout images in `docs/` are target layouts, not screenshots of a finished
  report.
- The three data traps (a text-typed `id`, blank cells that break a pivot average, and
  the class order that sorts alphabetically) are documented in
  `data/obesity_dictionary.md`.
