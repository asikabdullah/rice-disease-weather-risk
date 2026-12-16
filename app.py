from pathlib import Path
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import pymannkendall as mk
import requests
import streamlit as st
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).resolve().parent
IMG_DIR = BASE_DIR / "images"
LOCAL_ERA5_PATH = BASE_DIR / "data" / "bangladesh_6locs_daily_era5_1981_2024.csv.gz"

LOCATIONS = {
    "Dhaka (Original Study)": (23.8103, 90.4125),
    "Sylhet (Haor / High Rainfall)": (24.8949, 91.8687),
    "Mymensingh (Major Aman/Boro Belt)": (24.7471, 90.4203),
    "Barishal (Coastal Southwest)": (22.7010, 90.3535),
    "Bogura (Northern Belt)": (24.8465, 89.3773),
    "Rangpur (Northern Belt)": (25.7439, 89.2752),
}

st.set_page_config(
    page_title="Rice Disease Weather Risk in Bangladesh (1981–2030)",
    page_icon="🌦️",
    layout="wide",
)

st.title("🌦️ Rice Blast & Bacterial Leaf Blight Weather Risk in Bangladesh (1981–2030)")
st.caption(
    "44-Year Climate Trend Analysis (NASA POWER 1981–2024 • Mann–Kendall + 2030 Forecast) & Live 7-Day Open-Meteo Risk Monitor | "
    "Abdullah Al Jubair (M.S. in Plant Pathology)"
)


@st.cache_data
def load_all_local_era5() -> pd.DataFrame | None:
    if not LOCAL_ERA5_PATH.exists():
        return None
    df = pd.read_csv(LOCAL_ERA5_PATH, parse_dates=["date"])
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["blb_fav"] = (df["temp_mean"].between(25.0, 34.0)) & (df["rh_mean"] > 70.0)
    df["blast_fav"] = (df["temp_mean"].between(24.0, 28.0)) & (df["rh_max"] >= 90.0)
    return df


@st.cache_data(ttl=86400)
def fetch_daily_era5(location_name: str, lat: float, lon: float) -> pd.DataFrame:
    local_df = load_all_local_era5()
    if local_df is not None:
        sub = local_df[local_df["location"] == location_name].copy()
        if not sub.empty:
            return sub

    url = "https://archive-api.open-meteo.com/v1/archive"
    frames = []
    for start, end in [("1981-01-01", "2002-12-31"), ("2003-01-01", "2024-12-31")]:
        params = {
            "latitude": lat,
            "longitude": lon,
            "start_date": start,
            "end_date": end,
            "daily": "temperature_2m_mean,relative_humidity_2m_mean,relative_humidity_2m_max,precipitation_sum",
            "timezone": "Asia/Dhaka",
        }
        resp = requests.get(url, params=params, timeout=90)
        resp.raise_for_status()
        d = resp.json()["daily"]
        frames.append(
            pd.DataFrame(
                {
                    "date": pd.to_datetime(d["time"]),
                    "temp_mean": d["temperature_2m_mean"],
                    "rh_mean": d["relative_humidity_2m_mean"],
                    "rh_max": d["relative_humidity_2m_max"],
                    "precip_mm": d["precipitation_sum"],
                }
            )
        )
    df = pd.concat(frames, ignore_index=True)
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["blb_fav"] = (df["temp_mean"].between(25.0, 34.0)) & (df["rh_mean"] > 70.0)
    df["blast_fav"] = (df["temp_mean"].between(24.0, 28.0)) & (df["rh_max"] >= 90.0)
    return df


@st.cache_data(ttl=3600)
def fetch_live_7day(lat: float, lon: float) -> pd.DataFrame:
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_mean,relative_humidity_2m_mean,relative_humidity_2m_max,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Dhaka",
    }
    resp = requests.get(url, params=params, timeout=30)
    resp.raise_for_status()
    d = resp.json()["daily"]
    df = pd.DataFrame(
        {
            "date": pd.to_datetime(d["time"]),
            "temp_mean": d["temperature_2m_mean"],
            "rh_mean": d["relative_humidity_2m_mean"],
            "rh_max": d["relative_humidity_2m_max"],
            "precip_mm": d["precipitation_sum"],
        }
    )
    df["blb_fav"] = (df["temp_mean"].between(25.0, 34.0)) & (df["rh_mean"] > 70.0)
    df["blast_fav"] = (df["temp_mean"].between(24.0, 28.0)) & (df["rh_max"] >= 90.0)
    return df


loc_name = st.selectbox("Select Bangladesh Location (ERA5 + Live Forecast):", list(LOCATIONS.keys()))
lat, lon = LOCATIONS[loc_name]

tab1, tab2, tab3 = st.tabs(
    [
        "📈 44-Year Trend & 2030 Forecast (1981–2024)",
        "🚨 Live 7-Day Rice Disease Risk",
        "📊 Original Dhaka Study Figures & Thresholds",
    ]
)

# ======================= TAB 1: 44-YEAR ANALYSIS =======================
with tab1:
    try:
        with st.spinner(f"Loading 44 years of daily ERA5 weather for {loc_name}..."):
            df = fetch_daily_era5(loc_name, lat, lon)
    except Exception as exc:
        st.error(f"Could not fetch ERA5 data from Open-Meteo: {exc}")
        st.stop()

    season_opt = st.radio(
        "Filter Season:",
        ["Aman Season (Jul–Oct, 123 days)", "Full Year (Jan–Dec)", "Boro Season (Dec–Apr)"],
        horizontal=True,
    )
    if season_opt.startswith("Aman"):
        sub = df[df["month"].isin([7, 8, 9, 10])].copy()
    elif season_opt.startswith("Boro"):
        sub = df[df["month"].isin([12, 1, 2, 3, 4])].copy()
    else:
        sub = df.copy()

    yearly = (
        sub.groupby("year", as_index=False)
        .agg(blb_days=("blb_fav", "sum"), blast_days=("blast_fav", "sum"))
        .sort_values("year")
    )

    mk_blb = mk.original_test(yearly["blb_days"])
    mk_blast = mk.original_test(yearly["blast_days"])

    X_yr = yearly[["year"]].values
    reg_blb = LinearRegression().fit(X_yr, yearly["blb_days"].values)
    reg_blast = LinearRegression().fit(X_yr, yearly["blast_days"].values)
    pred_2030_blb = float(np.clip(reg_blb.predict([[2030]])[0], 0, 365))
    pred_2030_blast = float(np.clip(reg_blast.predict([[2030]])[0], 0, 365))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("BLB Favourable Days (Mean)", f"{yearly['blb_days'].mean():.1f} d/yr", delta=f"MK p = {mk_blb.p:.3f} ({mk_blb.trend})")
    m2.metric("Blast Favourable Days (Mean)", f"{yearly['blast_days'].mean():.1f} d/yr", delta=f"MK p = {mk_blast.p:.3f} ({mk_blast.trend})")
    m3.metric("BLB 2030 Linear Forecast", f"{pred_2030_blb:.1f} days")
    m4.metric("Blast 2030 Linear Forecast", f"{pred_2030_blast:.1f} days")

    future_years = np.arange(1981, 2031).reshape(-1, 1)
    fig_trend = go.Figure()
    fig_trend.add_trace(go.Scatter(x=yearly["year"], y=yearly["blb_days"], mode="lines+markers", name="BLB Days (Actual)", line=dict(color="#e53935")))
    fig_trend.add_trace(go.Scatter(x=future_years.flatten(), y=reg_blb.predict(future_years), mode="lines", name="BLB Trend → 2030", line=dict(color="#e53935", dash="dash")))
    fig_trend.add_trace(go.Scatter(x=yearly["year"], y=yearly["blast_days"], mode="lines+markers", name="Blast Days (Actual)", line=dict(color="#1e88e5")))
    fig_trend.add_trace(go.Scatter(x=future_years.flatten(), y=reg_blast.predict(future_years), mode="lines", name="Blast Trend → 2030", line=dict(color="#1e88e5", dash="dash")))
    fig_trend.update_layout(
        title=f"{loc_name} — {season_opt}: Disease-Favourable Days (1981–2024) & 2030 Linear Forecast",
        xaxis_title="Year",
        yaxis_title="Favourable Days",
        height=420,
    )
    st.plotly_chart(fig_trend, use_container_width=True)

    # Monthly Heatmap
    disease_hm = st.radio("Monthly Risk Heatmap Disease:", ["Bacterial Leaf Blight (BLB)", "Rice Blast"], horizontal=True)
    col_key = "blb_fav" if disease_hm.startswith("Bacterial") else "blast_fav"
    hm_df = df.groupby(["year", "month"], as_index=False)[col_key].sum()
    pivot = hm_df.pivot(index="month", columns="year", values=col_key)
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    pivot.index = [month_names[m - 1] for m in pivot.index]

    fig_hm = px.imshow(
        pivot,
        color_continuous_scale="YlOrRd",
        aspect="auto",
        title=f"{loc_name}: Monthly {disease_hm} Favourable Days (1981–2024)",
        labels={"x": "Year", "y": "Month", "color": "Days"},
    )
    st.plotly_chart(fig_hm, use_container_width=True)

# ======================= TAB 2: LIVE 7-DAY RISK =======================
with tab2:
    st.subheader(f"Live 7-Day Weather Risk for {loc_name}")
    try:
        live = fetch_live_7day(lat, lon)
    except Exception as exc:
        st.error(f"Could not fetch live forecast: {exc}")
        st.stop()

    blb_7d = int(live["blb_fav"].sum())
    blast_7d = int(live["blast_fav"].sum())
    c1, c2, c3 = st.columns(3)
    c1.metric("BLB-Favourable Days (Next 7d)", f"{blb_7d} / 7 days")
    c2.metric("Blast-Favourable Days (Next 7d)", f"{blast_7d} / 7 days")
    c3.metric("Total 7-Day Forecast Rainfall", f"{live['precip_mm'].sum():.1f} mm")

    live_disp = live.copy()
    live_disp["date"] = live_disp["date"].dt.strftime("%Y-%m-%d")
    live_disp["BLB Risk"] = live_disp["blb_fav"].map({True: "🔴 Favourable", False: "🟢 Low"})
    live_disp["Blast Risk"] = live_disp["blast_fav"].map({True: "🔴 Favourable", False: "🟢 Low"})
    st.dataframe(
        live_disp[["date", "temp_mean", "rh_mean", "rh_max", "precip_mm", "BLB Risk", "Blast Risk"]].rename(
            columns={
                "date": "Date",
                "temp_mean": "Mean Temp (°C)",
                "rh_mean": "Mean RH (%)",
                "rh_max": "Max RH (%)",
                "precip_mm": "Rain (mm)",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

# ======================= TAB 3: ORIGINAL FIGURES =======================
with tab3:
    st.subheader("Published Disease Weather Thresholds")
    st.markdown(
        """
        | Disease | Pathogen | Favourable Weather Threshold | Source |
        | :--- | :--- | :--- | :--- |
        | **Bacterial Leaf Blight (BLB)** | *Xanthomonas oryzae* pv. *oryzae* | Mean Temp `25–34 °C`, Mean RH `> 70%` | IRRI (2025) Manual on Biotic Stress Resistance Evaluation |
        | **Rice Blast** | *Magnaporthe oryzae* | Mean Temp `24–28 °C`, Max RH `≥ 90%` | Pacific Pests Fact Sheet 252; UC IPM Guidelines |
        """
    )
    cols = st.columns(3)
    for col, (fname, cap) in zip(
        cols,
        [
            ("aman_trend.png", "Aman Season Disease-Favourable Days (Dhaka)"),
            ("blb_heatmap.png", "Monthly BLB Risk Heatmap (Dhaka)"),
            ("forecast_2030.png", "2030 Linear Extrapolation Forecast"),
        ],
    ):
        fp = IMG_DIR / fname
        if fp.exists():
            col.image(str(fp), caption=cap, use_container_width=True)
