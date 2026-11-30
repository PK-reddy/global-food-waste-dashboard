import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots



# PAGE CONFIGURATION

st.set_page_config(
    page_title="Global Food Waste Intelligence",
    page_icon="FW",
    layout="wide",
    initial_sidebar_state="expanded",
)


# VISUAL SYSTEM

PALETTE = [
    "#00A676",
    "#FF6B35",
    "#2D9CDB",
    "#E83F6F",
    "#FFC145",
    "#7D5FFF",
    "#17BEBB",
    "#9C6644",
]

CONTINENT_COLORS = {
    "Africa": "#E83F6F",
    "Asia": "#00A676",
    "Europe": "#2D9CDB",
    "Europe/Asia": "#7D5FFF",
    "North America": "#FF6B35",
    "Oceania": "#17BEBB",
    "South America": "#FFC145",
}

px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = PALETTE

st.markdown(
    """
    <style>
        :root {
            --surface: rgba(255, 255, 255, 0.88);
            --surface-soft: #fffaf1;
            --page: #fff6d8;
            --ink: #21313b;
            --muted: #55666d;
            --soft-muted: #7a8a8f;
            --line: rgba(33, 49, 59, 0.13);
            --line-strong: rgba(0, 166, 118, 0.30);
            --green: #00a676;
            --orange: #ff6b35;
            --blue: #2d9cdb;
            --red: #e83f6f;
            --yellow: #ffc145;
            --teal: #17bebb;
            --violet: #7d5fff;
            --shadow: 0 16px 36px rgba(33, 49, 59, 0.13);
        }

        .stApp {
            background:
                linear-gradient(135deg, rgba(255, 193, 69, 0.42) 0%, rgba(0, 166, 118, 0.26) 32%, rgba(45, 156, 219, 0.24) 66%, rgba(232, 63, 111, 0.24) 100%),
                linear-gradient(180deg, #fff9dc 0%, #e8fff4 48%, #fff0f6 100%);
            color: var(--ink);
        }

        div[data-testid="stDecoration"],
        div[data-testid="stToolbar"],
        div[data-testid="stStatusWidget"],
        #MainMenu,
        footer {
            display: none !important;
            height: 0 !important;
            min-height: 0 !important;
            visibility: hidden !important;
        }

        header[data-testid="stHeader"] {
            background: transparent !important;
            pointer-events: none;
        }

        header[data-testid="stHeader"] button,
        section[data-testid="stSidebar"] button {
            pointer-events: auto;
        }

        header[data-testid="stHeader"] button[kind="header"],
        header[data-testid="stHeader"] button[data-testid="stBaseButton-header"],
        header[data-testid="stHeader"] button[data-testid="stBaseButton-headerNoPadding"],
        section[data-testid="stSidebar"] button[kind="header"],
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-header"],
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-headerNoPadding"] {
            align-items: center !important;
            background: rgba(255, 255, 255, 0.94) !important;
            border: 1px solid rgba(33, 49, 59, 0.16) !important;
            border-radius: 8px !important;
            box-shadow: 0 8px 20px rgba(33, 49, 59, 0.16) !important;
            color: var(--ink) !important;
            display: inline-flex !important;
            height: 2.2rem !important;
            justify-content: center !important;
            visibility: visible !important;
            width: 2.2rem !important;
        }

        header[data-testid="stHeader"] button[kind="header"]:hover,
        header[data-testid="stHeader"] button[data-testid="stBaseButton-header"]:hover,
        header[data-testid="stHeader"] button[data-testid="stBaseButton-headerNoPadding"]:hover,
        section[data-testid="stSidebar"] button[kind="header"]:hover,
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-header"]:hover,
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-headerNoPadding"]:hover {
            background: #ffffff !important;
            border-color: rgba(0, 166, 118, 0.44) !important;
            box-shadow: 0 10px 24px rgba(0, 166, 118, 0.18) !important;
        }

        header[data-testid="stHeader"] button[kind="header"] svg,
        header[data-testid="stHeader"] button[data-testid="stBaseButton-header"] svg,
        header[data-testid="stHeader"] button[data-testid="stBaseButton-headerNoPadding"] svg,
        section[data-testid="stSidebar"] button[kind="header"] svg,
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-header"] svg,
        section[data-testid="stSidebar"] button[data-testid="stBaseButton-headerNoPadding"] svg {
            color: var(--ink) !important;
            fill: currentColor !important;
            stroke: currentColor !important;
        }

        .block-container {
            padding-top: 1rem;
            padding-bottom: 3rem;
            max-width: 1480px;
        }

        section[data-testid="stSidebar"] {
            background:
                radial-gradient(circle at 18% 8%, rgba(255, 193, 69, 0.44), transparent 28%),
                radial-gradient(circle at 86% 34%, rgba(125, 95, 255, 0.34), transparent 30%),
                radial-gradient(circle at 42% 88%, rgba(23, 190, 187, 0.32), transparent 34%),
                linear-gradient(180deg, #102a43 0%, #123b4a 46%, #0f4f4d 100%);
            border-right: 1px solid rgba(255, 255, 255, 0.28);
            box-shadow: 12px 0 36px rgba(16, 42, 67, 0.24);
            color: #ffffff;
        }

        section[data-testid="stSidebar"] > div {
            padding-top: 1rem;
        }

        section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3 {
            color: #ffffff;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.96) 0%, rgba(245, 255, 250, 0.92) 100%);
            border: 1px solid rgba(255, 255, 255, 0.72);
            border-top: 4px solid var(--yellow);
            border-radius: 8px;
            box-shadow: 0 14px 30px rgba(10, 32, 48, 0.20);
            margin-bottom: 0.95rem;
            overflow: hidden;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] details {
            border: 0;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] summary {
            background:
                linear-gradient(90deg, rgba(255, 193, 69, 0.20), rgba(23, 190, 187, 0.16));
            border-bottom: 1px solid rgba(33, 49, 59, 0.08);
            font-weight: 850;
            letter-spacing: 0;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"],
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary,
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary *,
        section[data-testid="stSidebar"] [data-testid="stExpander"] label,
        section[data-testid="stSidebar"] [data-testid="stExpander"] label *,
        section[data-testid="stSidebar"] [data-testid="stExpander"] p,
        section[data-testid="stSidebar"] [data-testid="stExpander"] span,
        section[data-testid="stSidebar"] [data-testid="stExpander"] div {
            color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] svg {
            color: var(--ink) !important;
            fill: currentColor;
            stroke: currentColor;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] input,
        section[data-testid="stSidebar"] [data-testid="stExpander"] textarea {
            color: var(--ink) !important;
            -webkit-text-fill-color: var(--ink) !important;
            caret-color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] input::placeholder {
            color: var(--soft-muted) !important;
            -webkit-text-fill-color: var(--soft-muted) !important;
            opacity: 1;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] div[data-baseweb="tag"] {
            background: rgba(0, 166, 118, 0.16) !important;
            border: 1px solid rgba(0, 166, 118, 0.32) !important;
            border-radius: 8px !important;
        }

        section[data-testid="stSidebar"] [data-testid="stExpander"] div[data-baseweb="tag"] span {
            color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stCheckbox"] label,
        section[data-testid="stSidebar"] [data-testid="stCheckbox"] label * {
            color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] label {
            color: var(--ink) !important;
            font-weight: 720;
        }

        section[data-testid="stSidebar"] div[data-baseweb="select"] > div,
        section[data-testid="stSidebar"] div[data-baseweb="input"] > div {
            background: rgba(255, 255, 255, 0.98) !important;
            border: 1px solid rgba(0, 166, 118, 0.28) !important;
            border-radius: 8px;
            color: var(--ink) !important;
            box-shadow: 0 5px 14px rgba(33, 49, 59, 0.06);
        }

        section[data-testid="stSidebar"] div[data-baseweb="select"] *,
        section[data-testid="stSidebar"] div[data-baseweb="input"] * {
            color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stSlider"] [role="slider"] {
            background-color: var(--orange) !important;
            border-color: #ffffff !important;
            box-shadow: 0 0 0 3px rgba(255, 107, 53, 0.20);
        }

        .sidebar-brand {
            background:
                linear-gradient(135deg, rgba(255, 255, 255, 0.22) 0%, rgba(255, 255, 255, 0.10) 100%);
            backdrop-filter: blur(14px);
            border: 1px solid rgba(255, 255, 255, 0.32);
            border-radius: 8px;
            box-shadow: 0 18px 42px rgba(8, 27, 42, 0.30);
            margin-bottom: 1rem;
            overflow: hidden;
            padding: 1.15rem;
            position: relative;
        }

        .sidebar-brand::before {
            background: linear-gradient(90deg, var(--yellow), var(--orange), var(--teal), var(--blue));
            content: "";
            height: 5px;
            left: 0;
            position: absolute;
            right: 0;
            top: 0;
        }

        .sidebar-eyebrow {
            color: rgba(255, 255, 255, 0.82);
            font-size: 0.72rem;
            font-weight: 850;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.45rem;
        }

        .sidebar-title {
            color: #ffffff;
            font-size: 1.55rem;
            font-weight: 880;
            line-height: 1.05;
            text-shadow: 0 2px 16px rgba(8, 27, 42, 0.30);
        }

        .sidebar-copy {
            color: rgba(255, 255, 255, 0.88);
            font-size: 0.86rem;
            line-height: 1.38;
            margin-top: 0.65rem;
        }

        .sidebar-badge-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-top: 0.9rem;
        }

        .sidebar-badge {
            background: rgba(255, 255, 255, 0.16);
            border: 1px solid rgba(255, 255, 255, 0.26);
            border-radius: 999px;
            color: #ffffff;
            font-size: 0.72rem;
            font-weight: 780;
            padding: 0.34rem 0.55rem;
        }

        .sidebar-section-label {
            align-items: center;
            display: grid;
            gap: 0.65rem;
            grid-template-columns: auto 1fr;
            margin: 1rem 0 0.45rem 0;
        }

        .sidebar-section-index {
            align-items: center;
            background: linear-gradient(135deg, var(--yellow), var(--orange));
            border: 1px solid rgba(255, 255, 255, 0.45);
            border-radius: 8px;
            box-shadow: 0 8px 18px rgba(255, 107, 53, 0.22);
            color: #21313b;
            display: inline-flex;
            font-size: 0.76rem;
            font-weight: 900;
            height: 2rem;
            justify-content: center;
            width: 2rem;
        }

        .sidebar-section-title {
            color: #ffffff;
            font-size: 0.92rem;
            font-weight: 860;
            line-height: 1.05;
        }

        .sidebar-section-copy {
            color: rgba(255, 255, 255, 0.74);
            font-size: 0.72rem;
            font-weight: 650;
            margin-top: 0.18rem;
        }

        .sidebar-summary {
            background:
                linear-gradient(135deg, rgba(0, 166, 118, 0.96) 0%, rgba(23, 190, 187, 0.94) 44%, rgba(45, 156, 219, 0.96) 100%);
            border: 1px solid rgba(255, 255, 255, 0.50);
            border-radius: 8px;
            box-shadow: 0 18px 42px rgba(8, 27, 42, 0.26);
            margin-top: 1rem;
            padding: 1.05rem;
        }

        .sidebar-summary-kicker {
            color: rgba(255, 255, 255, 0.78);
            font-size: 0.7rem;
            font-weight: 840;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.2rem;
        }

        .sidebar-summary-title {
            color: #ffffff;
            font-size: 1.15rem;
            font-weight: 900;
            margin-bottom: 0.75rem;
        }

        .sidebar-stat-grid {
            display: grid;
            gap: 0.62rem;
            grid-template-columns: 1fr 1fr;
        }

        .sidebar-stat {
            background: rgba(255, 255, 255, 0.15);
            border: 1px solid rgba(255, 255, 255, 0.32);
            border-radius: 8px;
            padding: 0.7rem;
        }

        .sidebar-stat-label {
            color: rgba(255, 255, 255, 0.78);
            font-size: 0.68rem;
            font-weight: 760;
            text-transform: uppercase;
        }

        .sidebar-stat-value {
            color: #ffffff;
            font-size: 1rem;
            font-weight: 900;
            margin-top: 0.2rem;
        }

        .sidebar-footer-note {
            border-top: 1px solid rgba(255, 255, 255, 0.18);
            color: rgba(255, 255, 255, 0.70);
            font-size: 0.76rem;
            line-height: 1.35;
            margin-top: 1rem;
            padding-top: 0.8rem;
        }

        .hero-band {
            background:
                linear-gradient(135deg, rgba(255, 255, 255, 0.92) 0%, rgba(255, 241, 189, 0.96) 35%, rgba(216, 255, 240, 0.96) 68%, rgba(255, 224, 237, 0.96) 100%);
            border: 1px solid rgba(255, 255, 255, 0.72);
            border-radius: 8px;
            box-shadow: var(--shadow);
            margin-bottom: 1.15rem;
            padding: 1.35rem 1.45rem 1.45rem 1.45rem;
        }

        .eyebrow {
            color: var(--green);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }

        .hero-title {
            color: var(--ink);
            font-size: clamp(2rem, 4vw, 3.8rem);
            font-weight: 850;
            line-height: 1.02;
            letter-spacing: 0;
            margin: 0;
        }

        .hero-copy {
            color: var(--muted);
            font-size: 1.04rem;
            line-height: 1.55;
            max-width: 820px;
            margin-top: 0.8rem;
        }

        div[data-testid="metric-container"] {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.94) 0%, rgba(255, 250, 241, 0.90) 100%);
            border: 1px solid var(--line);
            border-top: 4px solid var(--yellow);
            border-radius: 8px;
            padding: 1rem 1.05rem;
            box-shadow: var(--shadow);
        }

        div[data-testid="metric-container"] label {
            color: var(--muted);
            font-weight: 700;
        }

        .kpi-card {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.96) 0%, rgba(255, 250, 241, 0.88) 100%);
            border: 1px solid var(--line);
            border-radius: 8px;
            box-shadow: var(--shadow);
            min-height: 142px;
            overflow: hidden;
            padding: 1rem 1.05rem 1.05rem 1.05rem;
            position: relative;
        }

        .kpi-card::before {
            background: var(--accent);
            content: "";
            height: 5px;
            left: 0;
            position: absolute;
            right: 0;
            top: 0;
        }

        .kpi-label {
            color: var(--accent);
            font-size: 0.78rem;
            font-weight: 860;
            letter-spacing: 0;
            line-height: 1.25;
            margin-bottom: 0.5rem;
            text-transform: uppercase;
        }

        .kpi-value {
            color: #17242c;
            font-size: clamp(1.35rem, 2vw, 1.85rem);
            font-weight: 900;
            line-height: 1.08;
            margin-bottom: 0.78rem;
        }

        .kpi-context {
            background: var(--accent-soft);
            border: 1px solid var(--accent-border);
            border-radius: 999px;
            color: #21313b;
            display: inline-flex;
            font-size: 0.82rem;
            font-weight: 780;
            line-height: 1.25;
            padding: 0.35rem 0.58rem;
        }

        .insight-card {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.94) 0%, rgba(232, 255, 244, 0.80) 100%);
            border: 1px solid var(--line);
            border-left: 5px solid var(--green);
            border-radius: 8px;
            padding: 1rem 1.05rem;
            min-height: 154px;
            box-shadow: var(--shadow);
        }

        .insight-label {
            color: var(--muted);
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.45rem;
        }

        .insight-value {
            color: var(--ink);
            font-size: 1.5rem;
            font-weight: 850;
            line-height: 1.1;
            margin-bottom: 0.55rem;
        }

        .insight-detail {
            color: var(--muted);
            font-size: 0.94rem;
            line-height: 1.42;
        }

        .section-kicker {
            color: var(--muted);
            font-size: 0.95rem;
            margin: -0.25rem 0 0.8rem 0;
        }

        .flow-header {
            border-left: 5px solid var(--green);
            background: rgba(255, 255, 255, 0.54);
            border-radius: 8px;
            margin: 1.2rem 0 0.9rem 0;
            padding: 0.75rem 0.95rem;
        }

        .flow-step {
            color: var(--green);
            font-size: 0.76rem;
            font-weight: 860;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.22rem;
        }

        .flow-title {
            color: var(--ink);
            font-size: 1.42rem;
            font-weight: 850;
            line-height: 1.18;
            margin-bottom: 0.28rem;
        }

        .flow-copy {
            color: var(--muted);
            font-size: 0.95rem;
            line-height: 1.42;
            max-width: 920px;
        }

        .feature-heading {
            background:
                linear-gradient(135deg, rgba(255, 255, 255, 0.82) 0%, rgba(216, 255, 240, 0.76) 100%);
            border: 1px solid rgba(0, 166, 118, 0.22);
            border-left: 5px solid var(--teal);
            border-radius: 8px;
            box-shadow: 0 10px 24px rgba(33, 49, 59, 0.09);
            margin: 1.15rem 0 0.9rem 0;
            padding: 0.8rem 1rem;
        }

        .feature-type {
            color: var(--teal);
            font-size: 0.74rem;
            font-weight: 880;
            letter-spacing: 0;
            text-transform: uppercase;
            margin-bottom: 0.22rem;
        }

        .feature-title {
            color: var(--ink);
            font-size: 1.22rem;
            font-weight: 880;
            line-height: 1.18;
            margin-bottom: 0.25rem;
        }

        .feature-copy {
            color: var(--muted);
            font-size: 0.92rem;
            line-height: 1.38;
        }

        .stTabs [data-baseweb="tab-list"] {
            gap: 0.35rem;
            border-bottom: 1px solid var(--line);
            margin-top: 1rem;
        }

        .stTabs [data-baseweb="tab"] {
            background: rgba(255, 255, 255, 0.36);
            border-radius: 8px 8px 0 0;
            color: var(--muted);
            font-weight: 750;
            padding: 0.7rem 1rem;
        }

        .stTabs [aria-selected="true"] {
            background:
                linear-gradient(135deg, rgba(255, 193, 69, 0.28), rgba(23, 190, 187, 0.22));
            color: var(--ink);
            border: 1px solid var(--line);
            border-bottom: 1px solid rgba(255, 255, 255, 0.80);
        }

        .stPlotlyChart {
            background:
                linear-gradient(180deg, rgba(255, 255, 255, 0.92) 0%, rgba(255, 250, 241, 0.86) 100%);
            border: 1px solid var(--line);
            border-radius: 8px;
            box-shadow: var(--shadow);
            margin: 0.35rem 0 1.05rem 0;
            padding: 0.35rem 0.45rem 0.1rem 0.45rem;
        }

        [data-testid="stDataFrame"] {
            background: rgba(255, 255, 255, 0.88);
            border: 1px solid var(--line);
            border-radius: 8px;
            box-shadow: var(--shadow);
            padding: 0.35rem;
        }

        [data-testid="stHorizontalBlock"] {
            gap: 1.25rem;
        }

        .small-note {
            color: var(--muted);
            font-size: 0.88rem;
            line-height: 1.45;
        }

        hr {
            border-top: 1px solid var(--line);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# LOAD DATA

@st.cache_data
def load_data():
    df = pd.read_csv("data/global_food_waste_cleaned.csv")
    df["country_map"] = df["country"].replace(
        {
            "USA": "United States",
            "UK": "United Kingdom",
        }
    )
    return df


df = load_data()



# BASIC VALIDATION


REQUIRED_COLUMNS = [
    "country",
    "year",
    "food_category",
    "total_waste_tons",
    "economic_loss_million_usd",
    "avg_waste_per_capita_kg",
    "population_million",
    "household_waste_pct",
    "waste_band",
    "household_waste_tons",
    "non_household_waste_tons",
    "loss_per_ton",
    "continent",
]

missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]

if missing_columns:
    st.error(
        "The following required columns are missing from the dataset: "
        + ", ".join(missing_columns)
    )
    st.stop()



# HELPERS


METRIC_OPTIONS = {
    "Total Waste": {
        "column": "total_waste_tons",
        "axis": "Total waste (tons)",
        "description": "waste volume",
    },
    "Economic Loss": {
        "column": "economic_loss_million_usd",
        "axis": "Economic loss (million USD)",
        "description": "reported financial exposure",
    },
    "Waste per Capita": {
        "column": "avg_waste_per_capita_kg",
        "axis": "Average waste per capita (kg)",
        "description": "individual waste burden",
    },
    "Household Share": {
        "column": "household_waste_pct",
        "axis": "Household share of waste (%)",
        "description": "household responsibility",
    },
    "Loss Intensity": {
        "column": "loss_per_ton",
        "axis": "Economic loss per ton",
        "description": "economic intensity",
    },
}

def summarize_by(data, group_cols):
    agg = {
        "total_waste_tons": "sum",
        "economic_loss_million_usd": "sum",
        "household_waste_tons": "sum",
        "non_household_waste_tons": "sum",
        "avg_waste_per_capita_kg": "mean",
        "population_million": "mean",
    }

    grouped = data.groupby(group_cols, as_index=False).agg(agg)
    grouped["household_waste_pct"] = np.where(
        grouped["total_waste_tons"] > 0,
        grouped["household_waste_tons"] / grouped["total_waste_tons"] * 100,
        0,
    )
    grouped["loss_per_ton"] = np.where(
        grouped["total_waste_tons"] > 0,
        grouped["economic_loss_million_usd"] / grouped["total_waste_tons"],
        0,
    )
    return grouped


def overall_metrics(data):
    total_waste = data["total_waste_tons"].sum()
    household_tons = data["household_waste_tons"].sum()

    return {
        "total_waste_tons": total_waste,
        "economic_loss_million_usd": data["economic_loss_million_usd"].sum(),
        "avg_waste_per_capita_kg": data["avg_waste_per_capita_kg"].mean(),
        "household_waste_pct": (household_tons / total_waste * 100)
        if total_waste
        else 0,
        "loss_per_ton": (data["economic_loss_million_usd"].sum() / total_waste)
        if total_waste
        else 0,
        "country_count": data["country"].nunique(),
        "category_count": data["food_category"].nunique(),
        "record_count": len(data),
    }


def compact_number(value, decimals=1):
    if pd.isna(value):
        return "n/a"

    abs_value = abs(value)
    if abs_value >= 1_000_000_000:
        return f"{value / 1_000_000_000:.{decimals}f}B"
    if abs_value >= 1_000_000:
        return f"{value / 1_000_000:.{decimals}f}M"
    if abs_value >= 1_000:
        return f"{value / 1_000:.{decimals}f}K"
    return f"{value:,.{decimals}f}"


def format_tons(value):
    return f"{compact_number(value)} tons"


def format_money_from_million(value):
    if pd.isna(value):
        return "n/a"

    dollars = value * 1_000_000
    abs_value = abs(dollars)
    if abs_value >= 1_000_000_000_000:
        return f"${dollars / 1_000_000_000_000:.1f}T"
    if abs_value >= 1_000_000_000:
        return f"${dollars / 1_000_000_000:.1f}B"
    if abs_value >= 1_000_000:
        return f"${dollars / 1_000_000:.1f}M"
    return f"${dollars:,.0f}"


def format_metric(column, value):
    if column == "total_waste_tons":
        return format_tons(value)
    if column == "economic_loss_million_usd":
        return format_money_from_million(value)
    if column == "avg_waste_per_capita_kg":
        return f"{value:.1f} kg"
    if column == "household_waste_pct":
        return f"{value:.1f}%"
    if column == "loss_per_ton":
        return f"{value:.3f}"
    return compact_number(value)


def percent_change(current, baseline):
    if baseline in (0, None) or pd.isna(baseline):
        return None
    return (current - baseline) / abs(baseline) * 100


def signed_percent(value):
    if value is None or pd.isna(value):
        return "n/a"
    sign = "+" if value >= 0 else ""
    return f"{sign}{value:.1f}%"


def chart_layout(
    fig,
    height=430,
    showlegend=True,
    legend_mode="top",
    legend_title="",
    colorbar=False,
):
    margin = dict(l=38, r=34, t=84, b=46)
    legend = dict(
        orientation="h",
        yanchor="bottom",
        y=1.04,
        xanchor="left",
        x=0,
        title=dict(text=legend_title, font=dict(size=11, color="#55666d")),
        font=dict(size=10, color="#21313b"),
        bgcolor="rgba(255, 255, 255, 0.78)",
        bordercolor="rgba(33, 49, 59, 0.12)",
        borderwidth=1,
        entrywidth=126,
        entrywidthmode="pixels",
        itemsizing="constant",
        itemwidth=30,
        tracegroupgap=4,
    )

    if legend_mode == "right" and showlegend:
        margin.update(r=176, t=78)
        legend.update(
            orientation="v",
            yanchor="top",
            y=1,
            xanchor="left",
            x=1.02,
            entrywidth=148,
            bgcolor="rgba(255, 255, 255, 0.86)",
        )

    if colorbar:
        margin["r"] = max(margin["r"], 92)

    fig.update_layout(
        height=height,
        margin=margin,
        font=dict(family="Inter, Arial, sans-serif", color="#21313b"),
        uniformtext=dict(mode="show", minsize=10),
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255, 250, 241, 0.68)",
        colorway=PALETTE,
        title=dict(
            font=dict(size=18, color="#21313b"),
            x=0,
            xanchor="left",
            y=0.98,
            yanchor="top",
        ),
        legend=legend,
        showlegend=showlegend,
        hoverlabel=dict(bgcolor="#21313b", font_color="#ffffff"),
        bargap=0.24,
    )
    fig.update_coloraxes(
        colorbar=dict(
            bgcolor="rgba(255, 255, 255, 0.86)",
            bordercolor="rgba(33, 49, 59, 0.12)",
            borderwidth=1,
            len=0.72,
            thickness=12,
            tickfont=dict(color="#21313b", size=11),
            title_font=dict(color="#21313b", size=12),
            ticklen=3,
            x=1.02,
            xanchor="left",
            y=0.5,
            yanchor="middle",
            outlinewidth=0,
        )
    )
    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        automargin=True,
        color="#21313b",
        linecolor="rgba(33, 49, 59, 0.28)",
        tickcolor="rgba(33, 49, 59, 0.28)",
    )
    fig.update_yaxes(
        gridcolor="rgba(33, 49, 59, 0.12)",
        zeroline=False,
        automargin=True,
        color="#21313b",
        linecolor="rgba(33, 49, 59, 0.28)",
        tickcolor="rgba(33, 49, 59, 0.28)",
        tickfont=dict(size=11, color="#21313b"),
        title_font=dict(size=12, color="#21313b"),
    )
    fig.update_xaxes(
        tickfont=dict(size=11, color="#21313b"),
        title_font=dict(size=12, color="#21313b"),
    )
    return fig


def insight_card(label, value, detail, accent="#00A676"):
    st.markdown(
        f"""
        <div class="insight-card" style="border-left-color:{accent};">
            <div class="insight-label">{label}</div>
            <div class="insight-value">{value}</div>
            <div class="insight-detail">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def flow_header(step, title, detail):
    st.markdown(
        f"""
        <div class="flow-header">
            <div class="flow-step">{step}</div>
            <div class="flow-title">{title}</div>
            <div class="flow-copy">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def feature_heading(feature_type, title, detail):
    st.markdown(
        f"""
        <div class="feature-heading">
            <div class="feature-type">{feature_type}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-copy">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def kpi_card(label, value, context, accent, accent_soft, accent_border):
    st.markdown(
        f"""
        <div class="kpi-card" style="--accent:{accent}; --accent-soft:{accent_soft}; --accent-border:{accent_border};">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-context">{context}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_chart(fig, config_overrides=None):
    config = {"displayModeBar": False, "responsive": True}
    if config_overrides:
        config.update(config_overrides)

    st.plotly_chart(
        fig,
        use_container_width=True,
        config=config,
    )


# SIDEBAR CONTROLS

with st.sidebar:
    st.markdown(
        f"""
        <div class="sidebar-brand">
            <div class="sidebar-eyebrow">Interactive intelligence suite</div>
            <div class="sidebar-title">Global Food Waste Command Center</div>
            <div class="sidebar-copy">Shape the analytical scope, tune the ranking lens, and inspect the resulting evidence from one control rail.</div>
            <div class="sidebar-badge-row">
                <div class="sidebar-badge">{len(df):,} records</div>
                <div class="sidebar-badge">{df["country"].nunique()} countries</div>
                <div class="sidebar-badge">{df["food_category"].nunique()} categories</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    continents = sorted(df["continent"].dropna().unique())
    min_year = int(df["year"].min())
    max_year = int(df["year"].max())

    st.markdown(
        """
        <div class="sidebar-section-label">
            <div class="sidebar-section-index">01</div>
            <div>
                <div class="sidebar-section-title">Scope Filters</div>
                <div class="sidebar-section-copy">Choose geography, category, and time span.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Scope Filters", expanded=True):
        selected_continents = st.multiselect(
            "Continents",
            options=continents,
            default=continents,
        )

        country_source = df[df["continent"].isin(selected_continents)]
        country_options = sorted(country_source["country"].dropna().unique())
        selected_countries = st.multiselect(
            "Countries",
            options=country_options,
            default=country_options,
        )

        category_source = df[df["country"].isin(selected_countries)]
        category_options = sorted(category_source["food_category"].dropna().unique())
        selected_categories = st.multiselect(
            "Food Categories",
            options=category_options,
            default=category_options,
        )

        selected_year_range = st.slider(
            "Year Range",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
        )

    st.markdown(
        """
        <div class="sidebar-section-label">
            <div class="sidebar-section-index">02</div>
            <div>
                <div class="sidebar-section-title">Analysis Settings</div>
                <div class="sidebar-section-copy">Control the focus metric and ranking depth.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.expander("Analysis Settings", expanded=True):
        selected_metric_label = st.selectbox(
            "Focus Metric",
            options=list(METRIC_OPTIONS.keys()),
        )
        selected_metric = METRIC_OPTIONS[selected_metric_label]["column"]
        selected_metric_axis = METRIC_OPTIONS[selected_metric_label]["axis"]

        top_n = st.slider(
            "Ranking Depth",
            min_value=5,
            max_value=20,
            value=10,
        )


filtered_df = df[
    (df["continent"].isin(selected_continents))
    & (df["country"].isin(selected_countries))
    & (df["food_category"].isin(selected_categories))
    & (df["year"] >= selected_year_range[0])
    & (df["year"] <= selected_year_range[1])
].copy()

if filtered_df.empty:
    st.warning("No records match the current scope.")
    st.stop()


# PRECOMPUTED VIEWS

all_metrics = overall_metrics(df)
scope_metrics = overall_metrics(filtered_df)

with st.sidebar:
    st.markdown(
        f"""
        <div class="sidebar-summary">
            <div class="sidebar-summary-kicker">Live selection</div>
            <div class="sidebar-summary-title">Current Scope</div>
            <div class="sidebar-stat-grid">
                <div class="sidebar-stat">
                    <div class="sidebar-stat-label">Records</div>
                    <div class="sidebar-stat-value">{scope_metrics["record_count"]:,}</div>
                </div>
                <div class="sidebar-stat">
                    <div class="sidebar-stat-label">Countries</div>
                    <div class="sidebar-stat-value">{scope_metrics["country_count"]:,}</div>
                </div>
                <div class="sidebar-stat">
                    <div class="sidebar-stat-label">Categories</div>
                    <div class="sidebar-stat-value">{scope_metrics["category_count"]:,}</div>
                </div>
                <div class="sidebar-stat">
                    <div class="sidebar-stat-label">Waste</div>
                    <div class="sidebar-stat-value">{compact_number(scope_metrics["total_waste_tons"])}</div>
                </div>
            </div>
            <div class="sidebar-footer-note">
                Controls update every dashboard view instantly. Use a narrower scope to reveal sharper patterns.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

country_summary = summarize_by(
    filtered_df, ["country", "country_map", "continent"]
).sort_values("total_waste_tons", ascending=False)
category_summary = summarize_by(filtered_df, ["food_category"]).sort_values(
    "total_waste_tons", ascending=False
)
continent_summary = summarize_by(filtered_df, ["continent"]).sort_values(
    "total_waste_tons", ascending=False
)
year_summary = summarize_by(filtered_df, ["year"]).sort_values("year")

metric_country_rank = country_summary.sort_values(selected_metric, ascending=False)

top_country = country_summary.iloc[0]
top_category = category_summary.iloc[0]
peak_year = year_summary.loc[year_summary["total_waste_tons"].idxmax()]

top_country_share = (
    top_country["total_waste_tons"] / scope_metrics["total_waste_tons"] * 100
)
top_category_share = (
    top_category["total_waste_tons"] / scope_metrics["total_waste_tons"] * 100
)

if len(year_summary) > 1:
    first_year = year_summary.iloc[0]
    last_year = year_summary.iloc[-1]
    waste_change = percent_change(
        last_year["total_waste_tons"], first_year["total_waste_tons"]
    )
else:
    first_year = year_summary.iloc[0]
    last_year = year_summary.iloc[0]
    waste_change = None

household_point_delta = (
    scope_metrics["household_waste_pct"] - all_metrics["household_waste_pct"]
)


# HEADER

st.markdown(
    """
    <div class="hero-band">
        <div class="eyebrow">Food waste intelligence</div>
        <h1 class="hero-title">Where waste concentrates, what it costs, and who can change it.</h1>
        <div class="hero-copy">
            A decision-focused view of global food waste across countries, food categories,
            years, economic loss, and household responsibility.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)



# TABS


PRIMARY_CHART_HEIGHT = 520
SUPPORT_CHART_HEIGHT = 430

tab_pulse, tab_geo, tab_category, tab_impact, tab_advanced = st.tabs(
    [
        "1. Pulse",
        "2. Geography",
        "3. Categories",
        "4. Impact",
        "5. Advanced Features",
    ]
)


# TAB 1: PULSE


with tab_pulse:
    flow_header(
        "Step 1",
        "Overall movement",
        "Waste volume over time is paired with household share, category mix, and continental burden.",
    )

    sig1, sig2, sig3, sig4 = st.columns(
        4, gap="large", vertical_alignment="top"
    )

    with sig1:
        insight_card(
            "Largest Country Hotspot",
            str(top_country["country"]),
            f"{format_tons(top_country['total_waste_tons'])}, or {top_country_share:.1f}% of selected waste.",
            accent="#E83F6F",
        )

    with sig2:
        insight_card(
            "Dominant Category",
            str(top_category["food_category"]),
            f"{format_tons(top_category['total_waste_tons'])}, or {top_category_share:.1f}% of selected waste.",
            accent="#00A676",
        )

    with sig3:
        insight_card(
            "Peak Waste Year",
            str(int(peak_year["year"])),
            f"{format_tons(peak_year['total_waste_tons'])} recorded in the selected scope.",
            accent="#2D9CDB",
        )

    with sig4:
        trend_text = (
            f"{signed_percent(waste_change)} from {int(first_year['year'])} to {int(last_year['year'])}."
            if waste_change is not None
            else "Single-year scope selected."
        )
        insight_card(
            "Trend Direction",
            "Waste rose" if waste_change and waste_change > 0 else "Waste eased"
            if waste_change and waste_change < 0
            else "Stable view",
            trend_text,
            accent="#FF6B35",
        )

    trend_fig = make_subplots(
        rows=2,
        cols=1,
        shared_xaxes=True,
        row_heights=[0.66, 0.34],
        vertical_spacing=0.08,
    )
    trend_fig.add_trace(
        go.Bar(
            x=year_summary["year"],
            y=year_summary["total_waste_tons"],
            name="Total waste",
            marker_color="#00A676",
            hovertemplate="Year %{x}<br>Waste %{y:,.0f} tons<extra></extra>",
        ),
        row=1,
        col=1,
    )
    trend_fig.add_trace(
        go.Scatter(
            x=year_summary["year"],
            y=year_summary["household_waste_pct"],
            name="Household share",
            mode="lines+markers",
            line=dict(color="#FF6B35", width=4, shape="linear"),
            marker=dict(
                size=10,
                color="#FF6B35",
                line=dict(color="#21313b", width=1),
            ),
            hovertemplate="Year %{x}<br>Household share %{y:.1f}%<extra></extra>",
        ),
        row=2,
        col=1,
    )
    trend_fig.update_layout(title="Waste Volume and Household Share Over Time")
    trend_fig.update_yaxes(
        title_text="Waste (tons)",
        row=1,
        col=1,
    )
    trend_fig.update_yaxes(
        title_text="Household share (%)",
        ticksuffix="%",
        row=2,
        col=1,
    )
    trend_fig.update_xaxes(
        title_text="Year",
        dtick=1,
        row=2,
        col=1,
    )
    chart_layout(trend_fig, height=PRIMARY_CHART_HEIGHT)
    show_chart(trend_fig)

    pulse_left, pulse_right = st.columns(
        [1, 1], gap="large", vertical_alignment="top"
    )

    with pulse_left:
        year_category = summarize_by(filtered_df, ["year", "food_category"])
        stream_fig = px.area(
            year_category,
            x="year",
            y="total_waste_tons",
            color="food_category",
            title="Category Mix Behind the Time Pattern",
            labels={
                "year": "Year",
                "total_waste_tons": "Waste (tons)",
                "food_category": "Category",
            },
        )
        chart_layout(
            stream_fig,
            height=SUPPORT_CHART_HEIGHT,
            legend_mode="right",
            legend_title="Food Category",
        )
        show_chart(stream_fig)

    with pulse_right:
        continent_fig = px.bar(
            continent_summary.sort_values("total_waste_tons"),
            x="total_waste_tons",
            y="continent",
            orientation="h",
            color="continent",
            color_discrete_map=CONTINENT_COLORS,
            title="Continental Waste Burden",
            labels={"total_waste_tons": "Waste (tons)", "continent": ""},
            hover_data={
                "economic_loss_million_usd": ":,.0f",
                "household_waste_pct": ":.1f",
                "continent": False,
            },
        )
        continent_fig.update_traces(
            hovertemplate="<b>%{y}</b><br>Waste %{x:,.0f} tons<extra></extra>"
        )
        chart_layout(continent_fig, height=SUPPORT_CHART_HEIGHT, showlegend=False)
        show_chart(continent_fig)


# TAB 2: GEOGRAPHY

with tab_geo:
    flow_header(
        "Step 2",
        "Geographic concentration",
        f"Country-level {METRIC_OPTIONS[selected_metric_label]['description']} is paired with ranked hotspots and concentration share.",
    )

    map_fig = px.choropleth(
        country_summary,
        locations="country_map",
        locationmode="country names",
        color=selected_metric,
        hover_name="country",
        hover_data={
            "country_map": False,
            "continent": True,
            "total_waste_tons": ":,.0f",
            "economic_loss_million_usd": ":,.0f",
            "household_waste_pct": ":.1f",
            selected_metric: ":,.2f",
        },
        color_continuous_scale=[
            [0.0, "#FFF4C4"],
            [0.45, "#00A676"],
            [0.72, "#FFC145"],
            [1.0, "#E83F6F"],
        ],
        title=f"Global Distribution by {selected_metric_label}",
        labels={selected_metric: selected_metric_axis},
    )
    map_fig.update_geos(
        showframe=False,
        showcoastlines=True,
        coastlinecolor="#dbe3dc",
        projection=dict(type="natural earth", scale=1),
        center=dict(lat=0, lon=0),
        fitbounds=False,
        lonaxis=dict(range=[-180, 180]),
        lataxis=dict(range=[-58, 85]),
        bgcolor="rgba(255,255,255,0)",
    )
    map_fig.update_layout(dragmode=False)
    map_fig.update_coloraxes(colorbar=dict(len=0.72, thickness=14))
    chart_layout(
        map_fig,
        height=PRIMARY_CHART_HEIGHT,
        showlegend=False,
        colorbar=True,
    )
    show_chart(
        map_fig,
        config_overrides={
            "scrollZoom": False,
            "doubleClick": False,
        },
    )

    geo_left, geo_right = st.columns(
        [1, 1], gap="large", vertical_alignment="top"
    )

    with geo_left:
        rank = metric_country_rank.head(top_n).sort_values(selected_metric)
        lollipop_x = np.ravel(
            np.column_stack(
                [
                    np.zeros(len(rank)),
                    rank[selected_metric],
                    np.full(len(rank), np.nan),
                ]
            )
        )
        lollipop_y = np.ravel(
            np.column_stack(
                [
                    rank["country"],
                    rank["country"],
                    np.full(len(rank), None),
                ]
            )
        )
        rank_fig = go.Figure()
        rank_fig.add_trace(
            go.Scatter(
                x=lollipop_x,
                y=lollipop_y,
                mode="lines",
                line=dict(color="rgba(33, 49, 59, 0.18)", width=4),
                hoverinfo="skip",
                showlegend=False,
            )
        )

        for continent, continent_rank in rank.groupby("continent", sort=False):
            rank_fig.add_trace(
                go.Scatter(
                    x=continent_rank[selected_metric],
                    y=continent_rank["country"],
                    name=continent,
                    mode="markers",
                    marker=dict(
                        size=15,
                        color=CONTINENT_COLORS.get(continent, "#7D5FFF"),
                        line=dict(color="#ffffff", width=2),
                    ),
                    customdata=np.stack(
                        [
                            continent_rank["total_waste_tons"],
                            continent_rank["economic_loss_million_usd"],
                            continent_rank["household_waste_pct"],
                        ],
                        axis=-1,
                    ),
                    hovertemplate=(
                        "<b>%{y}</b><br>"
                        + f"{selected_metric_axis}: "
                        + "%{x:,.2f}<br>"
                        + "Waste: %{customdata[0]:,.0f} tons<br>"
                        + "Economic loss: %{customdata[1]:,.0f}M USD<br>"
                        + "Household share: %{customdata[2]:.1f}%"
                        + "<extra></extra>"
                    ),
                )
            )

        rank_fig.update_layout(
            title=f"Lollipop Ranking: Top {top_n} Countries by {selected_metric_label}"
        )
        rank_fig.update_xaxes(
            title_text=selected_metric_axis,
            range=[0, rank[selected_metric].max() * 1.12],
        )
        rank_fig.update_yaxes(title_text="")
        chart_layout(
            rank_fig,
            height=SUPPORT_CHART_HEIGHT,
            legend_mode="right",
            legend_title="Continent",
        )
        show_chart(rank_fig)

    with geo_right:
        pareto = country_summary.head(top_n).copy()
        pareto["share_pct"] = (
            pareto["total_waste_tons"] / scope_metrics["total_waste_tons"] * 100
        )
        pareto["cumulative_share_pct"] = pareto["share_pct"].cumsum()

        pareto_order = pareto["country"].tolist()
        pareto_fig = make_subplots(
            rows=2,
            cols=1,
            shared_xaxes=True,
            row_heights=[0.62, 0.38],
            vertical_spacing=0.08,
        )
        pareto_fig.add_trace(
            go.Bar(
                x=pareto["country"],
                y=pareto["total_waste_tons"],
                name="Waste",
                marker_color="#2D9CDB",
                hovertemplate="%{x}<br>%{y:,.0f} tons<extra></extra>",
            ),
            row=1,
            col=1,
        )
        pareto_fig.add_trace(
            go.Scatter(
                x=pareto["country"],
                y=pareto["cumulative_share_pct"],
                name="Cumulative share",
                mode="lines+markers",
                line=dict(color="#E83F6F", width=4, shape="linear"),
                marker=dict(
                    size=9,
                    color="#E83F6F",
                    line=dict(color="#21313b", width=1),
                ),
                hovertemplate="%{x}<br>%{y:.1f}% cumulative<extra></extra>",
            ),
            row=2,
            col=1,
        )
        pareto_fig.update_layout(title=f"Top {top_n} Country Concentration")
        pareto_fig.update_yaxes(
            title_text="Waste (tons)",
            row=1,
            col=1,
        )
        pareto_fig.update_yaxes(
            title_text="Cumulative share",
            ticksuffix="%",
            range=[0, 105],
            row=2,
            col=1,
        )
        pareto_fig.update_xaxes(
            categoryorder="array",
            categoryarray=pareto_order,
            row=1,
            col=1,
        )
        pareto_fig.update_xaxes(
            title_text="Country",
            tickangle=-35,
            categoryorder="array",
            categoryarray=pareto_order,
            row=2,
            col=1,
        )
        chart_layout(pareto_fig, height=SUPPORT_CHART_HEIGHT)
        show_chart(pareto_fig)


# TAB 3: CATEGORIES

with tab_category:
    flow_header(
        "Step 3",
        "Category strategy",
        "Category volume, economic intensity, continental pressure, and risk-band composition are shown as one category view.",
    )

    category_portfolio = category_summary.copy()
    portfolio_fig = px.scatter(
        category_portfolio,
        x="total_waste_tons",
        y="loss_per_ton",
        size="economic_loss_million_usd",
        color="food_category",
        text="food_category",
        title="Category Portfolio: Scale Versus Loss Intensity",
        labels={
            "total_waste_tons": "Waste volume (tons)",
            "loss_per_ton": "Loss intensity",
            "economic_loss_million_usd": "Economic loss (million USD)",
            "food_category": "Category",
        },
        hover_data={
            "household_waste_pct": ":.1f",
            "avg_waste_per_capita_kg": ":.1f",
        },
        size_max=58,
    )
    portfolio_fig.add_vline(
        x=category_portfolio["total_waste_tons"].median(),
        line_dash="dash",
        line_color="#9aa7a0",
    )
    portfolio_fig.add_hline(
        y=category_portfolio["loss_per_ton"].median(),
        line_dash="dash",
        line_color="#9aa7a0",
    )
    portfolio_fig.update_traces(
        textposition="top center",
        textfont=dict(size=11, color="#21313b"),
        marker=dict(line=dict(color="#ffffff", width=1.5), opacity=0.86),
    )
    chart_layout(
        portfolio_fig,
        height=PRIMARY_CHART_HEIGHT,
        legend_mode="right",
        legend_title="Food Category",
    )
    show_chart(portfolio_fig)

    treemap_fig = px.treemap(
        category_summary,
        path=[px.Constant("Selected Scope"), "food_category"],
        values="total_waste_tons",
        color="loss_per_ton",
        color_continuous_scale=[
            [0.0, "#00A676"],
            [0.52, "#FFC145"],
            [1.0, "#E83F6F"],
        ],
        title="Category Share Treemap: Waste Scale and Loss Intensity",
        labels={
            "total_waste_tons": "Waste (tons)",
            "loss_per_ton": "Loss intensity",
            "food_category": "Food category",
        },
        hover_data={
            "economic_loss_million_usd": ":,.0f",
            "household_waste_pct": ":.1f",
        },
    )
    treemap_fig.update_traces(
        marker=dict(line=dict(color="#ffffff", width=1.5)),
        texttemplate="<b>%{label}</b><br>%{percentRoot:.1%}",
        textfont=dict(color="#21313b", size=13),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Waste: %{value:,.0f} tons<br>"
            "Share of scope: %{percentRoot:.1%}"
            "<extra></extra>"
        ),
    )
    chart_layout(
        treemap_fig,
        height=SUPPORT_CHART_HEIGHT,
        showlegend=False,
        colorbar=True,
    )
    show_chart(treemap_fig)

    cat_left, cat_right = st.columns(
        [1, 1], gap="large", vertical_alignment="top"
    )

    with cat_left:
        cat_cont = summarize_by(filtered_df, ["food_category", "continent"])
        heat_fig = px.density_heatmap(
            cat_cont,
            x="continent",
            y="food_category",
            z="total_waste_tons",
            histfunc="sum",
            color_continuous_scale=[
                [0.0, "#FFF4C4"],
                [0.5, "#2D9CDB"],
                [1.0, "#E83F6F"],
            ],
            title="Category Hotspots by Continent",
            labels={
                "continent": "Continent",
                "food_category": "Food category",
                "total_waste_tons": "Waste (tons)",
            },
        )
        heat_fig.update_coloraxes(colorbar=dict(len=0.70, thickness=12))
        chart_layout(
            heat_fig,
            height=SUPPORT_CHART_HEIGHT,
            showlegend=False,
            colorbar=True,
        )
        show_chart(heat_fig)

    with cat_right:
        band_data = (
            filtered_df.groupby(["food_category", "waste_band"], as_index=False)
            .agg(records=("country", "count"))
            .sort_values("food_category")
        )
        band_order = ["Low", "Medium", "High", "Very High"]
        band_fig = px.bar(
            band_data,
            x="records",
            y="food_category",
            color="waste_band",
            orientation="h",
            category_orders={"waste_band": band_order},
            color_discrete_map={
                "Low": "#00A676",
                "Medium": "#2D9CDB",
                "High": "#FFC145",
                "Very High": "#E83F6F",
            },
            title="Risk Band Composition by Category",
            labels={
                "records": "Record count",
                "food_category": "",
                "waste_band": "Waste band",
            },
        )
        chart_layout(
            band_fig,
            height=SUPPORT_CHART_HEIGHT,
            legend_mode="right",
            legend_title="Waste Band",
        )
        show_chart(band_fig)


# TAB 4: IMPACT

with tab_impact:
    flow_header(
        "Step 4",
        "Cost and responsibility",
        "Economic exposure is connected with household and non-household responsibility across the selected scope.",
    )

    impact_grid = summarize_by(filtered_df, ["country", "food_category", "continent"])

    impact_fig = px.scatter(
        impact_grid,
        x="total_waste_tons",
        y="economic_loss_million_usd",
        size="avg_waste_per_capita_kg",
        color="food_category",
        hover_name="country",
        hover_data={
            "continent": True,
            "household_waste_pct": ":.1f",
            "loss_per_ton": ":.3f",
            "avg_waste_per_capita_kg": ":.1f",
        },
        title="Economic Exposure by Country and Category",
        labels={
            "total_waste_tons": "Waste volume (tons)",
            "economic_loss_million_usd": "Economic loss (million USD)",
            "avg_waste_per_capita_kg": "Per-capita waste (kg)",
            "food_category": "Food category",
        },
        size_max=42,
    )

    if len(impact_grid) > 1 and impact_grid["total_waste_tons"].nunique() > 1:
        slope, intercept = np.polyfit(
            impact_grid["total_waste_tons"],
            impact_grid["economic_loss_million_usd"],
            1,
        )
        x_line = np.linspace(
            impact_grid["total_waste_tons"].min(),
            impact_grid["total_waste_tons"].max(),
            100,
        )
        impact_fig.add_trace(
            go.Scatter(
                x=x_line,
                y=slope * x_line + intercept,
                mode="lines",
                name="Exposure trend",
                line=dict(color="#21313b", dash="dash", width=4),
                opacity=0.95,
                hoverinfo="skip",
            )
        )

    impact_fig.update_traces(marker=dict(line=dict(color="#ffffff", width=1)))
    chart_layout(
        impact_fig,
        height=PRIMARY_CHART_HEIGHT,
        legend_mode="right",
        legend_title="Food Category",
    )
    show_chart(impact_fig)

    impact_left, impact_right = st.columns(
        [1, 1], gap="large", vertical_alignment="top"
    )

    with impact_left:
        responsibility = continent_summary[
            ["continent", "household_waste_tons", "non_household_waste_tons"]
        ].copy()
        responsibility = responsibility.melt(
            id_vars="continent",
            value_vars=["household_waste_tons", "non_household_waste_tons"],
            var_name="source",
            value_name="tons",
        )
        responsibility["source"] = responsibility["source"].replace(
            {
                "household_waste_tons": "Household",
                "non_household_waste_tons": "Non-household",
            }
        )
        responsibility_fig = px.bar(
            responsibility,
            x="tons",
            y="continent",
            color="source",
            orientation="h",
            barmode="stack",
            color_discrete_map={
                "Household": "#00A676",
                "Non-household": "#2D9CDB",
            },
            title="Household Versus Non-Household Waste by Continent",
            labels={"tons": "Waste (tons)", "continent": "", "source": ""},
        )
        responsibility_fig.update_traces(
            hovertemplate="<b>%{y}</b><br>%{legendgroup}: %{x:,.0f} tons<extra></extra>"
        )
        chart_layout(
            responsibility_fig,
            height=SUPPORT_CHART_HEIGHT,
            legend_mode="right",
            legend_title="Waste Source",
        )
        show_chart(responsibility_fig)

    with impact_right:
        household_rank = country_summary.sort_values(
            "household_waste_pct", ascending=False
        ).head(top_n)
        household_fig = px.bar(
            household_rank.sort_values("household_waste_pct"),
            x="household_waste_pct",
            y="country",
            color="total_waste_tons",
            orientation="h",
            color_continuous_scale=[
                [0.0, "#FFF4C4"],
                [0.7, "#FFC145"],
                [1.0, "#E83F6F"],
            ],
            title=f"Top {top_n} Countries by Household Share",
            labels={
                "household_waste_pct": "Household share (%)",
                "country": "",
                "total_waste_tons": "Waste (tons)",
            },
            hover_data={"total_waste_tons": ":,.0f"},
        )
        household_fig.update_xaxes(ticksuffix="%")
        household_fig.update_coloraxes(colorbar=dict(len=0.70, thickness=12))
        chart_layout(
            household_fig,
            height=SUPPORT_CHART_HEIGHT,
            showlegend=False,
            colorbar=True,
        )
        show_chart(household_fig)


# TAB 5: ADVANCED FEATURES

with tab_advanced:
    flow_header(
        "Advanced features",
        "Rubric evidence in one place",
        "This tab groups the required advanced dashboard features: summary metrics, a fully filtered table, and an adaptive chart driven by the table filters.",
    )

    feature_heading(
        "Advanced Feature 1: Summary Metrics",
        "At least two summary metrics",
        "Four KPI cards summarise total waste, economic exposure, per-capita waste, and household share for the selected scope.",
    )

    adv_kpi1, adv_kpi2, adv_kpi3, adv_kpi4 = st.columns(
        4, gap="large", vertical_alignment="top"
    )

    with adv_kpi1:
        kpi_card(
            "Waste in Scope",
            format_tons(scope_metrics["total_waste_tons"]),
            f"{scope_metrics['total_waste_tons'] / all_metrics['total_waste_tons'] * 100:.1f}% of dataset",
            "#00A676",
            "rgba(0, 166, 118, 0.14)",
            "rgba(0, 166, 118, 0.34)",
        )

    with adv_kpi2:
        kpi_card(
            "Economic Exposure",
            format_money_from_million(scope_metrics["economic_loss_million_usd"]),
            f"{scope_metrics['economic_loss_million_usd'] / all_metrics['economic_loss_million_usd'] * 100:.1f}% of dataset",
            "#E83F6F",
            "rgba(232, 63, 111, 0.14)",
            "rgba(232, 63, 111, 0.34)",
        )

    with adv_kpi3:
        kpi_card(
            "Mean Per-Capita Waste",
            f"{scope_metrics['avg_waste_per_capita_kg']:.1f} kg",
            f"{signed_percent(percent_change(scope_metrics['avg_waste_per_capita_kg'], all_metrics['avg_waste_per_capita_kg']))} vs dataset avg",
            "#2D9CDB",
            "rgba(45, 156, 219, 0.14)",
            "rgba(45, 156, 219, 0.34)",
        )

    with adv_kpi4:
        kpi_card(
            "Household Share",
            f"{scope_metrics['household_waste_pct']:.1f}%",
            f"{household_point_delta:+.1f} pts vs dataset",
            "#FF6B35",
            "rgba(255, 107, 53, 0.15)",
            "rgba(255, 107, 53, 0.36)",
        )

    feature_heading(
        "Advanced Feature 2: Interactive Data Table",
        "Filtering and sorting table",
        "Use the compact search box and sort selector to inspect the selected records interactively.",
    )

    TABLE_SORT_OPTIONS = {
        "Total Waste": "total_waste_tons",
        "Economic Loss": "economic_loss_million_usd",
        "Per-Capita Waste": "avg_waste_per_capita_kg",
        "Household Share": "household_waste_pct",
        "Loss Intensity": "loss_per_ton",
        "Year": "year",
        "Country": "country",
        "Food Category": "food_category",
    }

    TABLE_DIMENSION_OPTIONS = {
        "Food Category": "food_category",
        "Country": "country",
        "Continent": "continent",
        "Year": "year",
        "Waste Band": "waste_band",
    }

    table_columns = [
        "country",
        "continent",
        "year",
        "food_category",
        "waste_band",
        "total_waste_tons",
        "economic_loss_million_usd",
        "avg_waste_per_capita_kg",
        "household_waste_pct",
        "loss_per_ton",
    ]

    table_base = filtered_df[table_columns].copy()

    filter_col1, filter_col2, filter_col3 = st.columns(
        [1.2, 1, 1], gap="large", vertical_alignment="bottom"
    )

    with filter_col1:
        table_search = st.text_input(
            "Table Search",
            placeholder="Search country, continent, category, band, or year",
            key="adv_table_search",
        )

    with filter_col2:
        table_sort_label = st.selectbox(
            "Sort Table By",
            options=list(TABLE_SORT_OPTIONS.keys()),
            key="adv_table_sort",
        )

    with filter_col3:
        max_table_rows = min(200, len(filtered_df))
        table_limit = st.slider(
            "Rows Shown",
            min_value=1,
            max_value=max_table_rows,
            value=min(50, max_table_rows),
            key="adv_table_rows",
        )

    table_view = table_base.copy()

    if table_search:
        searchable = table_view.astype(str).agg(" | ".join, axis=1)
        table_view = table_view[
            searchable.str.contains(table_search, case=False, regex=False, na=False)
        ]

    table_sort_column = TABLE_SORT_OPTIONS[table_sort_label]
    table_sort_ascending = table_sort_column in {
        "country",
        "food_category",
        "continent",
        "waste_band",
        "year",
    }
    table_view = table_view.sort_values(
        table_sort_column,
        ascending=table_sort_ascending,
    )

    if table_view.empty:
        st.info("No table records match the current table filter.")
    else:
        st.caption(
            f"Showing {min(table_limit, len(table_view)):,} of {len(table_view):,} records after table filtering. Click any table column header for additional quick sorting."
        )
        st.dataframe(
            table_view.head(table_limit),
            use_container_width=True,
            hide_index=True,
            column_config={
                "country": st.column_config.TextColumn("Country"),
                "continent": st.column_config.TextColumn("Continent"),
                "year": st.column_config.NumberColumn("Year", format="%d"),
                "food_category": st.column_config.TextColumn("Food Category"),
                "waste_band": st.column_config.TextColumn("Waste Band"),
                "total_waste_tons": st.column_config.NumberColumn(
                    "Waste (tons)",
                    format="%.0f",
                ),
                "economic_loss_million_usd": st.column_config.NumberColumn(
                    "Economic Loss (M USD)",
                    format="%.0f",
                ),
                "avg_waste_per_capita_kg": st.column_config.NumberColumn(
                    "Per-Capita Waste (kg)",
                    format="%.1f",
                ),
                "household_waste_pct": st.column_config.NumberColumn(
                    "Household Share (%)",
                    format="%.1f",
                ),
                "loss_per_ton": st.column_config.NumberColumn(
                    "Loss Intensity",
                    format="%.3f",
                ),
            },
        )

    feature_heading(
        "Advanced Feature 3: Adaptive Chart Type",
        "Chart generated from the filtered table",
        "Choose a chart type or leave it on Auto. The visual below is rebuilt from the current interactive table filters.",
    )

    chart_ctrl1, chart_ctrl2, chart_ctrl3 = st.columns(
        3, gap="large", vertical_alignment="bottom"
    )

    with chart_ctrl1:
        chart_type = st.selectbox(
            "Chart Type",
            options=["Auto", "Bar", "Line", "Scatter", "Treemap"],
            key="adv_chart_type",
        )

    with chart_ctrl2:
        chart_dimension_label = st.selectbox(
            "Chart Breakdown",
            options=list(TABLE_DIMENSION_OPTIONS.keys()),
            key="adv_chart_dimension",
        )

    with chart_ctrl3:
        chart_metric_label = st.selectbox(
            "Chart Metric",
            options=[
                "Total Waste",
                "Economic Loss",
                "Per-Capita Waste",
                "Household Share",
                "Loss Intensity",
            ],
            key="adv_chart_metric",
        )

    chart_dimension = TABLE_DIMENSION_OPTIONS[chart_dimension_label]
    chart_metric = TABLE_SORT_OPTIONS[chart_metric_label]

    if table_view.empty:
        st.info("No chart can be generated because the table filter returned no rows.")
    else:
        chart_group = (
            table_view.groupby(chart_dimension, as_index=False)
            .agg(
                total_waste_tons=("total_waste_tons", "sum"),
                economic_loss_million_usd=("economic_loss_million_usd", "sum"),
                avg_waste_per_capita_kg=("avg_waste_per_capita_kg", "mean"),
                household_waste_pct=("household_waste_pct", "mean"),
                loss_per_ton=("loss_per_ton", "mean"),
                records=("country", "count"),
            )
            .sort_values(chart_metric, ascending=False)
        )

        resolved_chart_type = chart_type
        if chart_type == "Auto":
            if table_view["year"].nunique() > 1 and chart_dimension != "year":
                resolved_chart_type = "Line"
            elif chart_group[chart_dimension].nunique() > 10:
                resolved_chart_type = "Treemap"
            elif chart_metric in {"total_waste_tons", "economic_loss_million_usd"}:
                resolved_chart_type = "Bar"
            else:
                resolved_chart_type = "Scatter"

        st.caption(
            f"Chart source: {len(table_view):,} filtered table rows. Active chart type: {resolved_chart_type}."
        )

        if resolved_chart_type == "Line":
            if chart_dimension == "year":
                line_group = (
                    table_view.groupby("year", as_index=False)
                    .agg(
                        total_waste_tons=("total_waste_tons", "sum"),
                        economic_loss_million_usd=("economic_loss_million_usd", "sum"),
                        avg_waste_per_capita_kg=("avg_waste_per_capita_kg", "mean"),
                        household_waste_pct=("household_waste_pct", "mean"),
                        loss_per_ton=("loss_per_ton", "mean"),
                    )
                    .sort_values("year")
                )
                adaptive_chart = px.line(
                    line_group,
                    x="year",
                    y=chart_metric,
                    markers=True,
                    title=f"Filtered Table Line Chart by Year: {chart_metric_label}",
                    labels={"year": "Year", chart_metric: chart_metric_label},
                )
            else:
                line_group = (
                    table_view.groupby(["year", chart_dimension], as_index=False)
                    .agg(
                        total_waste_tons=("total_waste_tons", "sum"),
                        economic_loss_million_usd=("economic_loss_million_usd", "sum"),
                        avg_waste_per_capita_kg=("avg_waste_per_capita_kg", "mean"),
                        household_waste_pct=("household_waste_pct", "mean"),
                        loss_per_ton=("loss_per_ton", "mean"),
                    )
                    .sort_values("year")
                )
                adaptive_chart = px.line(
                    line_group,
                    x="year",
                    y=chart_metric,
                    color=chart_dimension,
                    markers=True,
                    title=f"Filtered Table Line Chart by {chart_dimension_label}",
                    labels={
                        "year": "Year",
                        chart_metric: chart_metric_label,
                        chart_dimension: chart_dimension_label,
                    },
                )
            adaptive_chart.update_traces(line=dict(width=3), marker=dict(size=8))
            chart_layout(
                adaptive_chart,
                height=SUPPORT_CHART_HEIGHT,
                legend_mode="right" if chart_dimension != "year" else "top",
                legend_title=chart_dimension_label if chart_dimension != "year" else "",
            )

        elif resolved_chart_type == "Scatter":
            adaptive_chart = px.scatter(
                chart_group,
                x="total_waste_tons",
                y="economic_loss_million_usd",
                size="records",
                color=chart_dimension,
                hover_name=chart_dimension,
                title=f"Filtered Table Scatter: Waste, Cost, and {chart_dimension_label}",
                labels={
                    "total_waste_tons": "Waste (tons)",
                    "economic_loss_million_usd": "Economic loss (M USD)",
                    "records": "Records",
                    chart_dimension: chart_dimension_label,
                },
                size_max=42,
            )
            adaptive_chart.update_traces(
                marker=dict(line=dict(color="#ffffff", width=1.2), opacity=0.86)
            )
            chart_layout(
                adaptive_chart,
                height=SUPPORT_CHART_HEIGHT,
                legend_mode="right",
                legend_title=chart_dimension_label,
            )

        elif resolved_chart_type == "Treemap":
            adaptive_chart = px.treemap(
                chart_group,
                path=[px.Constant("Filtered Table"), chart_dimension],
                values=chart_metric,
                color=chart_metric,
                color_continuous_scale=[
                    [0.0, "#00A676"],
                    [0.55, "#FFC145"],
                    [1.0, "#E83F6F"],
                ],
                title=f"Filtered Table Treemap by {chart_dimension_label}",
                labels={chart_metric: chart_metric_label},
            )
            adaptive_chart.update_traces(
                marker=dict(line=dict(color="#ffffff", width=1.4)),
                texttemplate="<b>%{label}</b><br>%{percentRoot:.1%}",
                textfont=dict(color="#21313b", size=13),
            )
            chart_layout(
                adaptive_chart,
                height=SUPPORT_CHART_HEIGHT,
                showlegend=False,
                colorbar=True,
            )

        else:
            bar_data = chart_group.head(top_n).sort_values(chart_metric)
            adaptive_chart = px.bar(
                bar_data,
                x=chart_metric,
                y=chart_dimension,
                orientation="h",
                color=chart_metric,
                color_continuous_scale=[
                    [0.0, "#00A676"],
                    [0.55, "#FFC145"],
                    [1.0, "#E83F6F"],
                ],
                title=f"Filtered Table Bar Chart: {chart_metric_label} by {chart_dimension_label}",
                labels={
                    chart_metric: chart_metric_label,
                    chart_dimension: chart_dimension_label,
                },
                hover_data={"records": ":,"},
            )
            adaptive_chart.update_traces(cliponaxis=False)
            chart_layout(
                adaptive_chart,
                height=SUPPORT_CHART_HEIGHT,
                showlegend=False,
                colorbar=True,
            )

        show_chart(adaptive_chart)


# FOOTER

st.markdown("---")
st.markdown(
    """
    <div class="small-note">
        Scope is controlled from the sidebar. Percent changes and shares recalculate after every filter update.
    </div>
    """,
    unsafe_allow_html=True,
)
