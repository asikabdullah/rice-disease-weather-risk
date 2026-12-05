# 🌾 Bangladesh Crop Yield Analysis (1961–2018)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/asikabdullah/bangladesh-crop-yield-analysis/blob/main/Bangladesh_Crop_Yield_Analysis.ipynb)

How far has Bangladesh come in rice and potato productivity, how does it compare with its neighbours, and where is it heading?

This project analyses almost 60 years of FAO crop yield data to track Bangladesh's progress, measure the yield gap with leading Asian producers, and build a simple, honestly evaluated forecast of rice yield to 2030.

![Rice yield: Bangladesh vs neighbours](images/rice_vs_neighbours.png)

## Questions

1. How have rice and potato yields in Bangladesh changed since 1961?
2. In which decade did yields grow fastest?
3. How does Bangladesh compare with India, Pakistan, Vietnam, China, Thailand, Indonesia and the world average?
4. How large is the yield gap with the best producer?
5. If recent trends continue, what rice yield can we expect by 2030?

## Key findings

| Finding | Result |
|---|---|
| Rice yield growth, 1961 → 2018 | **1.70 → 4.74 t/ha (≈2.8×)** |
| Potato yield growth, 1961 → 2018 | **6.15 → 20.41 t/ha (≈3.3×)** |
| Fastest rice growth | **1990–2000, ≈3.1% per year** |
| Recent rice growth | **2010–2018, ≈1.1% per year** (slowing) |
| Rice yield vs world, 2018 | Bangladesh 4.74 t/ha vs world 4.68 t/ha |
| Rice yield gap with China, 2018 | **2.29 t/ha** |
| 2030 rice yield forecast | **≈5.26–5.80 t/ha** (two trend scenarios) |

- Bangladesh's rice yield nearly tripled and is now slightly **above the world average**, but still well behind China, Vietnam and Indonesia.
- Growth has **slowed since 2010**. A linear model trained on 2000–2013 over-predicted every test year (2014–2018), which revealed the slowdown.
- Closing the yield gap will likely depend on improved varieties, irrigation, balanced fertilizer use and better control of yield-limiting diseases such as rice blast and bacterial leaf blight.

![Two forecast scenarios](images/forecast_scenarios.png)

## Methods

- **Data cleaning:** renamed columns, checked missing values, filtered Bangladesh and comparison countries
- **Exploratory analysis:** yield trends for rice, potato, wheat and maize
- **Growth analysis:** compound annual growth rate (CAGR) by decade
- **Benchmarking:** 2018 comparison with neighbours and the world; yield gap with the best producer
- **Forecasting:** linear regression (scikit-learn) with a time-based train/test split (train 2000–2013, test 2014–2018), then two scenarios (trend from 2000 and trend from 2010)

| | |
|---|---|
| ![Yield trends](images/bd_yield_trends.png) | ![Growth by decade](images/growth_by_decade.png) |
| ![2018 comparison](images/yield_2018_comparison.png) | ![Forecast](images/rice_forecast_2030.png) |

## Limitations

- Linear trends assume the past simply continues. They ignore climate change, new varieties, disease outbreaks, floods and policy changes, so the forecasts are baselines, not predictions.
- National averages hide large differences between seasons (Aus, Aman, Boro) and between districts.
- The dataset ends in 2018.

## Run it yourself

**Easiest:** click the **Open in Colab** badge above, then *Runtime → Run all*. The data loads directly from GitHub, so no download is needed.

**Locally:**
```bash
git clone https://github.com/asikabdullah/bangladesh-crop-yield-analysis.git
cd bangladesh-crop-yield-analysis
pip install -r requirements.txt
jupyter notebook Bangladesh_Crop_Yield_Analysis.ipynb
```

## Tools

Python · pandas · NumPy · matplotlib · seaborn · scikit-learn · Jupyter / Google Colab

## Next steps

- Add climate data (NASA POWER temperature and rainfall) to test whether hot or wet years have lower yields
- Compare other forecasting models (polynomial regression, Prophet)
- Build an interactive dashboard (Power BI or Streamlit)
- Extend the analysis to wheat and maize

## Data source

FAO crop yield data, via [Our World in Data](https://ourworldindata.org/crop-yields), as published by the [TidyTuesday project](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-09-01) (2020-09-01, "Global Crop Yields").

## Author

**Abdullah Al Jubair**<br>
M.S. in Plant Pathology, Sher-e-Bangla Agricultural University, Bangladesh

- 🔗 LinkedIn: [kbd-asik-abdullah-sau](https://www.linkedin.com/in/kbd-asik-abdullah-sau/)
- 🎓 Google Scholar: [profile](https://scholar.google.com/citations?user=CRaH0-kAAAAJ)
- 🆔 ORCID: [0009-0001-8443-2104](https://orcid.org/0009-0001-8443-2104)
- 💻 GitHub: [asikabdullah](https://github.com/asikabdullah)
