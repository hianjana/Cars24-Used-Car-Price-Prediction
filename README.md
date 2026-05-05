# 🚗 Cars24 Used Car Price Prediction

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Scrapy](https://img.shields.io/badge/Web%20Scraping-Playwright-green)
![ML](https://img.shields.io/badge/ML-Random%20Forest-orange)
![PowerBI](https://img.shields.io/badge/Dashboard-Power%20BI-yellow)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

> *"Can we predict the price of a used car before it's listed — using only publicly 
> available data scraped directly from Cars24?"*  
> This end-to-end project answers that question — from web scraping to ML model deployment.

---

## 🎯 Objective

Build a machine learning model to predict the price of used cars listed on Cars24,
using data scraped directly from the platform across **15 Indian cities** and 
**24 car brands**.

---

## 🕷️ Data Collection — Web Scraping

This project begins where most stop — at the data source itself.

A custom web scraper was built using **Playwright** to extract real-time listings 
directly from Cars24, orchestrated via a **Windows batch script** to automate 
scraping across all city-brand combinations.

| Scraping Detail | Value |
|----------------|-------|
| Cities Covered | 15 (Bangalore, Mumbai, Delhi-NCR, Chennai, Hyderabad, Pune, Gurgaon, Noida, Kochi, Lucknow, Trivandrum, Coimbatore, Mysore, Mangalore, Ajmer) |
| Brands Covered | 24 (Maruti, Hyundai, Honda, Tata, BMW, Mercedes-Benz, Porsche and more) |
| Raw Records | 6,967 |
| Final Clean Records | 6,196 |

**Files:**
- `cars24_scraper.py` — Playwright-based web scraper
- `Bat_file_code.txt` — Batch script to automate city × brand scraping
- `cars24_all_data.csv` — Raw scraped dataset

---

## 📦 Dataset Features

| Feature | Description |
|---------|-------------|
| city | City where the car is listed |
| brand | Car manufacturer |
| price | Listed price (target variable) |
| year | Manufacturing year |
| kilometers_driven | Total kilometers driven |
| fuel_type | Petrol / Diesel / CNG / Electric / Hybrid |
| transmission | Manual / Automatic |
| ownership | Number of previous owners |

---

## ⚙️ Feature Engineering

Rich features were engineered to improve model performance:

- **age_of_car** — Current year minus manufacturing year
- **country_of_origin** — Mapped each brand to its country (India, Germany, Japan, USA, UK etc.)
- **segment** — Classified brands as Premium / Mid-Premium / Non-Premium
- **tier** — City tier classification (Tier 1 / 2 / 3)
- **region** — North India / South India / West India
- **Log transformation** — Applied to price and kilometers_driven to handle skewness

---

## 🔍 Analysis Sections

1. **Data Loading & Pre-processing** — Duplicate removal, null handling, type conversion
2. **Feature Engineering** — Brand mapping, city tiering, age calculation, log transforms
3. **Exploratory Data Analysis** — Distribution plots, categorical analysis, correlation heatmap
4. **Outlier Detection** — Boxplots, log transformation to normalise skewed features
5. **Model Building** — Linear Regression, Decision Tree, Random Forest
6. **Hyperparameter Tuning** — RandomizedSearchCV and GridSearchCV
7. **Model Evaluation** — R2, Adjusted R2, MAE, RMSE, MAPE

---

## 📊 Model Performance

| Model | Train R2 | Test R2 | Notes |
|-------|----------|---------|-------|
| Linear Regression | 0.59 | 0.53 | Underfitting |
| Decision Tree | 1.00 | 0.71 | Overfitting |
| Random Forest (default) | 0.98 | 0.80 | Mild overfitting |
| **Random Forest (GridSearchCV)** | **0.97** | **0.81** | ✅ Best model |

**Best Model Parameters:**
- n_estimators: 300
- max_depth: None
- max_features: 0.8
- min_samples_split: 4
- min_samples_leaf: 1

**OOB Score: 0.886** — Model generalises well to unseen data.

---

## 💡 Key EDA Findings

- Most cars listed are from **Gurgaon and Noida** (North India dominates)
- **Petrol and Manual** transmission cars are most common
- Most cars are **non-premium segment** from **German brands** (Jeep, MG)
- **Majority of cars are first-ownership** — previously owned once
- Most listed cars are **around 8 years old**
- Price and kilometers_driven are both **right-skewed** — log transformation applied

---

## 📈 Power BI Dashboard

An interactive Power BI dashboard was built from the cleaned dataset to visualise 
pricing trends, brand distribution, city-wise analysis and segment breakdown.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Core programming |
| Playwright | Web scraping Cars24 |
| Pandas, NumPy | Data manipulation |
| Matplotlib, Seaborn | Visualisation |
| Scikit-learn | ML modelling and tuning |
| Power BI | Interactive dashboard |

---

## 📁 Project Structure

    Cars24-Used-Car-Price-Prediction/
    ├── Capstone.ipynb                    # Main analysis and ML notebook
    ├── cars24_scraper.py                 # Playwright web scraper
    ├── Bat_file_code.txt                 # Batch automation script
    ├── cars24_all_data.csv               # Raw scraped dataset
    ├── Capstone_Dashboard.pbix           # Power BI dashboard
    ├── Cars24_Used_Car_Market_Analysis.pptx  # Presentation
    └── README.md

---

**Author:** Anjana Ambika | **Date:** February 2026
