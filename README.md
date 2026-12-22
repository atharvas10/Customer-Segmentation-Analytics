# Customer Segmentation Analytics using K-Means Clustering


## Internship Details

- **Company:** CODTECH IT SOLUTIONS PVT. LTD.
- **Intern ID:** CIS1084
- **Project:** Customer Segmentation Analyticss

## 1. Project Overview
This project uses Machine Learning to segment customers based on their purchasing behaviour. K-Means clustering is applied to group customers into meaningful segments using Recency, Frequency and Monetary (RFM) analysis.

## 2. Objectives
- Analyze customer purchasing behaviour.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Apply RFM analysis.
- Build a K-Means clustering model.
- Visualize customer segments.
- Develop an interactive Streamlit dashboard.

## 3. Technologies Used
- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Plotly
- Streamlit
- Jupyter Notebook

## 4. Methodology
1. Dataset collection from Kaggle.
2. Data cleaning and preprocessing.
3. Exploratory Data Analysis.
4. RFM feature calculation.
5. Log transformation and feature scaling.
6. Optimal cluster selection using Elbow Method and Silhouette Score.
7. Customer segmentation using K-Means.
8. PCA visualization.
9. Interactive dashboard development.

## 5. Customer Segments

### Cluster 0 – Occasional Customers
Customers with lower purchase frequency and lower average spending.

### Cluster 1 – Loyal High-Value Customers
Customers with higher purchase frequency, recent purchases and higher average spending.

## 6. Model Results
- Total customers analyzed: 4,338
- Number of clusters: 2
- Silhouette Score: 0.4328

## 7. Dashboard Features
- Customer overview and KPI metrics.
- Customer distribution visualization.
- Spending and purchase frequency analysis.
- Recency analysis.
- Interactive customer segment filters.
- Customer data table and CSV download.

## 8. Project Structure
- Dataset – Original and processed datasets.
- Notebook – Jupyter Notebook and analysis.
- Graphs – Generated visualizations.
- Screenshots – Dashboard and project outputs.
- dashboard.py – Interactive dashboard application.

## 9. Conclusion
The project successfully groups customers into two segments based on purchasing behaviour. These insights can help businesses understand customer value, improve customer retention and develop targeted marketing strategies.

## 10. How to Run
Install the required libraries:

`pip install pandas numpy matplotlib seaborn scikit-learn streamlit plotly`

Run the dashboard:

`python -m streamlit run dashboard.py`
