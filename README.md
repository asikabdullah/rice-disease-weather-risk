# 🌦️ Rice Disease Weather Risk in Bangladesh (1981–2024)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/asikabdullah/rice-disease-weather-risk/blob/main/Rice_Disease_Weather_Risk_Bangladesh.ipynb)

Is Bangladesh's weather becoming more favourable for rice blast and bacterial leaf blight? This project analyses 44 years of daily weather data for Dhaka to find out.

![Aman season disease-favourable days](images/aman_trend.png)

## Questions

1. In which months is the weather most favourable for each disease?
2. Have disease-favourable days increased from 1981 to 2024?
3. What does a simple forecast suggest for 2030?

## Key findings

| Finding | Result |
|---|---|
| BLB-favourable days per Aman season | **110–123 of 123 days** |
| Blast-favourable days per Aman season | **5–37 days** (highly variable) |
| BLB trend 1981–2024 | No significant change (p = 0.098) |
| Blast trend 1981–2024 | No significant change (p = 0.497) |
| BLB forecast for 2030 | **~120 days** (essentially unchanged) |
| Blast forecast for 2030 | **~18 days** |

**Main conclusion:** Climate change has NOT dramatically shifted disease-favourable weather in Dhaka over the past 44 years. BLB risk is already near its ceiling, so control depends on **resistant varieties and field management**, not weather. Blast is highly weather-driven and variable, which makes it a good candidate for a **weather-based early warning system**.

## Disease weather thresholds

| Disease | Pathogen | Favourable weather | Source |
|---|---|---|---|
| **Bacterial leaf blight (BLB)** | *Xanthomonas oryzae* pv. *oryzae* | Temp 25–34 °C, RH > 70% | IRRI (2025) Manual on Biotic Stress Resistance Evaluation |
| **Rice blast** | *Magnaporthe oryzae* | Temp 24–28 °C, RH ≥ 90% | Pacific Pests fact sheet 252; UC IPM guidelines |

## Visualizations

### Monthly BLB risk heatmap
![BLB heatmap](images/blb_heatmap.png)

### 2030 forecast (linear extrapolation)
![2030 forecast](images/forecast_2030.png)

## Methods

- **Weather data:** Open-Meteo Historical Weather API (ERA5 reanalysis), 1981–2024
- **Disease thresholds:** published IRRI, Pacific Pests and UC IPM guidelines
- **Trend test:** Mann–Kendall (pymannkendall)
- **Forecast:** Linear regression (scikit-learn)

## Limitations

- Measures **weather risk only**, not actual disease outbreaks
- Single location (Dhaka). Sylhet, Mymensingh and Barishal may differ
- Simple linear forecast, not a true CMIP6 climate projection
- The BLB rule is broad; a stricter rule (adding rainfall) could show subtler change

## Run it yourself

Click the **Open in Colab** badge at the top, then *Runtime → Run all*. The weather data loads straight from the Open-Meteo API, so no download is needed.

## Author

**Abdullah Al Jubair**<br>
M.S. in Plant Pathology, Sher-e-Bangla Agricultural University, Bangladesh

- 🔗 LinkedIn: [kbd-asik-abdullah-sau](https://www.linkedin.com/in/kbd-asik-abdullah-sau/)
- 🎓 Google Scholar: [profile](https://scholar.google.com/citations?user=CRaH0-kAAAAJ)
- 🆔 ORCID: [0009-0001-8443-2104](https://orcid.org/0009-0001-8443-2104)
- 💻 GitHub: [asikabdullah](https://github.com/asikabdullah)
