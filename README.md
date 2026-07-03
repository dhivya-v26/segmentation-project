# 📊 Online Retail Customer Segmentation & RFM Analytics Dashboard

An end-to-end **customer segmentation project** built on the classic *Online Retail* transactional dataset. The project cleans raw e-commerce transaction data, engineers **RFM (Recency, Frequency, Monetary)** metrics, segments customers into actionable groups, and surfaces the results through an interactive **Streamlit dashboard** with individual customer profiling, segment analytics, time-series trends, and seasonal/festival insights.

---

## 🖼️ Dashboard Preview

### Overview
KPI cards, customer distribution by segment, and revenue contribution by segment.

![Overview - Metrics](screenshots/01_overview_metrics.png)
![Overview - Segment Summary](screenshots/02_overview_segment_summary.png)

### Customer Profile
Look up any customer by ID to see their buying pattern, predicted next purchase window, purchase history, and personalized product recommendations.

![Customer Profile - Search](screenshots/03_customer_profile_search.png)
![Customer Profile - Timeline & Prediction](screenshots/04_customer_profile_timeline.png)
![Customer Profile - Recommendations](screenshots/05_customer_profile_recommendations.png)

### Segment Analysis
RFM heatmap across segments and a filterable/searchable customer list per segment.

![Segment Analysis - Heatmap](screenshots/06_segment_analysis_heatmap.png)
![Segment Analysis - Customer List](screenshots/07_segment_analysis_customer_list.png)

### Time Analysis
Monthly revenue trends, quarterly/hourly/daily breakdowns, and a month-by-month festival & marketing opportunity calendar.

![Time Analysis - Monthly Trend](screenshots/08_time_analysis_monthly_trend.png)
![Time Analysis - Hourly & Daily](screenshots/09_time_analysis_hourly_daily.png)
![Time Analysis - Festival Calendar](screenshots/10_time_analysis_festival_calendar.png)

### Seasonal Analysis
Season-wise key events, top-selling products, and a drill-down into *why* a specific product peaks in a given month/season.

![Seasonal Analysis - Key Events](screenshots/11_seasonal_analysis_key_events.png)
![Seasonal Analysis - Product Deep Dive](screenshots/12_seasonal_analysis_product_deepdive.png)

---

## 🎯 Key Features

- **Data cleaning pipeline** — removes cancelled orders, missing customer IDs, and invalid quantity/price records.
- **RFM feature engineering** — computes Recency, Frequency, and Monetary value per customer, then scores each on a 1–5 quintile scale.
- **Rule-based customer segmentation** into 8 actionable segments: `Champions`, `Loyal Customers`, `Potential Loyalists`, `New Customers`, `At Risk`, `Cant Lose Them`, `Needs Attention`, and `Lost`.
- **Interactive 5-page Streamlit dashboard**:
  - 🏠 **Overview** — high-level KPIs and segment-wise revenue distribution.
  - 👤 **Customer Profile** — per-customer purchase timeline, next-purchase prediction, and product recommendations.
  - 📦 **Segment Analysis** — RFM heatmap and searchable customer lists by segment.
  - 📅 **Time Analysis** — monthly/quarterly/hourly/daily revenue trends plus a festival & marketing-opportunity calendar.
  - 🌍 **Seasonal Analysis** — seasonal top products, segment-wise buying behavior, and product-level "why does this sell" insights.
- **Cohort and time-pattern analysis** (peak sales hours/days, seasonal quarters) explored in the accompanying Jupyter notebook.

---

## 🧠 Methodology

1. **Data Cleaning**
   - Dropped records with missing `CustomerID` or `Description`.
   - Removed cancelled orders (`InvoiceNo` starting with `C`).
   - Removed non-positive `Quantity` and `UnitPrice` values.
   - Derived `TotalAmount = Quantity × UnitPrice`.

2. **RFM Metric Calculation** (per customer)
   - **Recency** — days since the customer's last purchase (relative to one day after the last invoice date in the dataset).
   - **Frequency** — number of unique invoices.
   - **Monetary** — total revenue generated.

3. **RFM Scoring**
   - Each metric is split into 5 quantile-based bins (`pd.qcut`) and scored 1–5 (5 = best).

4. **Segmentation Rules**

   | Condition (R, F, M scores) | Segment |
   |---|---|
   | R ≥ 4, F ≥ 4, M ≥ 4 | Champions |
   | R ≥ 3, F ≥ 3, M ≥ 3 | Loyal Customers |
   | R ≥ 4, F ≤ 2 | New Customers |
   | R ≥ 3, F ≤ 2, M ≤ 2 | Potential Loyalists |
   | R ≤ 2, F ≥ 3, M ≥ 3 | At Risk |
   | R ≤ 2, F ≤ 2, M ≥ 3 | Cant Lose Them |
   | R ≤ 2, F ≤ 2, M ≤ 2 | Lost |
   | *(everything else)* | Needs Attention |

5. **Downstream Analytics** — segment revenue contribution, RFM heatmaps, monthly/cohort revenue trends, peak sales hours/days, and seasonal purchase drivers (mapped to UK retail calendar events/festivals per month) feed the dashboard.

---

## 🗂️ Project Structure

```
online-retail-segmentation/
│
├── online_retail_segmentation.ipynb   # EDA, cleaning, RFM engineering & segmentation (source of truth)
├── app.py                             # Streamlit dashboard application
├── requirements.txt                   # Python dependencies
├── README.md                          # Project documentation (this file)
├── screenshots/                       # Dashboard preview images
│   ├── 01_overview_metrics.png
│   ├── 02_overview_segment_summary.png
│   ├── 03_customer_profile_search.png
│   ├── 04_customer_profile_timeline.png
│   ├── 05_customer_profile_recommendations.png
│   ├── 06_segment_analysis_heatmap.png
│   ├── 07_segment_analysis_customer_list.png
│   ├── 08_time_analysis_monthly_trend.png
│   ├── 09_time_analysis_hourly_daily.png
│   ├── 10_time_analysis_festival_calendar.png
│   ├── 11_seasonal_analysis_key_events.png
│   └── 12_seasonal_analysis_product_deepdive.png
└── data/                               # (not tracked in git — see Dataset section)
    ├── Online Retail.csv
    ├── transactions_cleaned.csv
    ├── rfm_segmentation_results.csv
    └── rfm_segment_summary.csv
```

---

## 📦 Dataset

This project uses the **Online Retail** dataset (transactional data for a UK-based online retailer, covering all purchases between December 2010 and December 2011). It is not included in this repository due to its size — download it from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/352/online+retail) and place it at the path referenced in the notebook (or update the path to match your local setup).

The notebook (`online_retail_segmentation.ipynb`) processes the raw file and exports three derived files consumed by the dashboard:
- `transactions_cleaned.csv`
- `rfm_segmentation_results.csv`
- `rfm_segment_summary.csv`

---

## ⚙️ Tech Stack

| Category | Tools |
|---|---|
| Language | Python 3.10+ |
| Data Processing | pandas, numpy |
| Visualization (EDA) | matplotlib, seaborn |
| Dashboard | Streamlit |
| Interactive Charts | Plotly |
| Environment | Jupyter Notebook |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/online-retail-segmentation.git
cd online-retail-segmentation
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add the dataset
Download the [Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail) and place it in a `data/` folder in the project root (or update the file path in the notebook to match your setup).

### 5. Run the notebook to generate processed data
Open `online_retail_segmentation.ipynb` in Jupyter and run all cells. This produces `transactions_cleaned.csv` and `rfm_segmentation_results.csv`, which the dashboard depends on.

### 6. Launch the dashboard
```bash
streamlit run app.py
```
The app will open at `http://localhost:8501`.

---

## ⚠️ Notes / Known Limitations

- `app.py` currently loads data from hardcoded absolute paths (`RFM_PATH`, `TXN_PATH`). Update these to relative paths (e.g. `./data/rfm_segmentation_results.csv`) before deploying or sharing the app so it runs on any machine.
- Segmentation thresholds are rule-based (quantile cut-offs); they are tuned for this dataset's distribution and may need re-calibration for other datasets.
- The product recommendation logic in the Customer Profile page is a simple co-purchase/segment-based heuristic, not a trained recommender model.

---

## 🔮 Future Enhancements

- Parameterize data paths via a config file or environment variables.
- Replace the rule-based segmentation with a clustering approach (e.g. K-Means on scaled RFM features) for comparison.
- Add a proper collaborative-filtering or market-basket-based recommendation engine.
- Containerize the app with Docker for one-command deployment.
- Add automated tests for the data cleaning and segmentation pipeline.

---

## 📄 License

This project is open-sourced for educational and portfolio purposes. Add a license of your choice (e.g. MIT) via a `LICENSE` file if you plan to share or accept contributions.

---

## 👤 Author

Built by **Dhivya** as a hands-on data analytics / customer segmentation project combining exploratory data analysis, RFM modeling, and interactive dashboarding.
