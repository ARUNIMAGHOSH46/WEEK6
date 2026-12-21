# Interactive Sales Dashboard — Week 6

Sales analytics with Pandas, Seaborn, Matplotlib, Plotly and Streamlit.

## Dataset
`data/sales_data.csv`: 100 rows and 8 columns (Date, Product, Quantity, Price, Customer_ID, Region, Total_Sales, Month).

**Data provenance:** Reused from the user's earlier Week 5 practice project archive. That archive disclosed the records as synthetic practice data, not original business records. Treat the displayed metrics as demonstration results only. Replace this CSV with the authorized original dataset before making real-world claims.

## Features
- Seaborn line, bar, box, violin plots and correlation heatmap
- Interactive Plotly line, bar, pie, histogram, box and scatter charts
- Product, region and date filters, KPI cards and filtered CSV download
- Jupyter notebook, PDF guide, chart exports and demo GIF

## Windows Setup
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
## Run
```powershell
streamlit run dashboard.py
```
Open the local URL printed in terminal (normally http://localhost:8501).
For notebook: `jupyter notebook` then open `dashboard.ipynb` and select Run All.

## Structure
```text
interactive-sales-dashboard/
├── data/sales_data.csv
├── visualizations/
├── screenshots/
├── dashboard.ipynb
├── dashboard.py
├── dashboard_demo.gif
├── requirements.txt
├── README.md
└── reports/documentation.pdf
```
