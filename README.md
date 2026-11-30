# Global Food Waste Dashboard

Which food categories account for the most waste in a selected country? Does the ranking change when you switch from tons wasted to economic loss? This Streamlit dashboard lets sustainability teams, policy analysts, and researchers explore those questions and inspect the records behind each chart.

The project combines a Python exploratory data analysis (EDA) notebook with an interactive Plotly dashboard. The supplied dataset contains **5,000 records covering 20 countries, 8 food categories, and 7 years (2018–2024)**.

## Explore the dashboard

Filter by continent, country, food category, and year range. Then choose a metric and the number of ranked results to display.

| View | What you can explore |
| --- | --- |
| **Pulse** | Track changes over time and compare the contribution of each continent within the selected filters. |
| **Geography** | Explore a country map and see how country rankings change when you switch metrics. |
| **Categories** | Compare food categories using a treemap, heatmap, and breakdown of records by waste band. |
| **Impact** | Examine the relationship between waste volume and economic loss, and compare estimated household and non-household waste. |
| **Advanced Features** | Search and sort individual records, then build a chart from the filtered table. |

## Data preparation and findings

The notebook checks for missing values, duplicate rows, invalid household percentages, and outliers. It standardises column names, maps countries to continents, and calculates waste bands, estimated household waste in tons, and economic loss per ton.

- The dataset contained **no missing values or exact duplicate rows**.
- Reported household waste shares ranged from approximately **30% to 70%**. The notebook uses each record’s percentage and total tonnage to estimate household waste.
- Population figures vary substantially within the same country. Treat population-based indicators and country rankings as exploratory. The stakeholder note recommends checking the Kaggle data against authoritative sources before using it for policy decisions.

## Run the dashboard

### 1. Prepare the dashboard data

Open `global_food_waste_eda.ipynb` in Google Colab and run the cells in order. When prompted, upload `global_food_wastage_dataset.csv`. The notebook generates and downloads `global_food_waste_cleaned.csv`.

Create a `data` folder beside `app(1).py` and place the cleaned CSV inside it. The dashboard reads this exact path:

```text
data/global_food_waste_cleaned.csv
```

### 2. Install dependencies and launch

From the folder containing `app(1).py` and `requirements.txt`, run the following on macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run 'app(1).py'
```

Open the local URL printed by Streamlit.

## Project files

| File | Purpose |
| --- | --- |
| `app(1).py` | Streamlit application with interactive Plotly charts, filters, rankings, and a record explorer |
| `global_food_wastage_dataset.csv` | Original input data |
| `global_food_waste_eda.ipynb` | Colab notebook for data validation, exploration, and cleaned CSV export |
| `global_food_waste_eda.ipynb - Colab.pdf` | Readable PDF version of the notebook |
| `stakeholder_note_global_food_waste_dashboard.pdf` | Intended audience, analytical use cases, and limitations |
| `requirements.txt` | Python dependencies for the dashboard |
