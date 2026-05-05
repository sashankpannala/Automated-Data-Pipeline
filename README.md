# 🚀 Automated Data Pipeline & Insight Engine

## 📌 Overview

This project builds a **fully automated data pipeline** that ingests raw data, processes it, stores it in a database, generates insights, and visualizes them in real-time.

The system is designed to automatically update insights whenever new data is added — eliminating manual intervention.

---

## 🧠 Problem Statement

Many businesses rely on:

* Manual data updates
* Delayed insights
* Error-prone reporting

This leads to slow decision-making and inefficiencies.

---

## 💡 Solution

This project implements an end-to-end automated system that:

1. Extracts data from CSV files
2. Transforms and cleans the data
3. Loads it into a PostgreSQL database
4. Automatically generates insights
5. Displays results in a live dashboard

---

## ⚙️ Tech Stack

* Python
* Pandas
* PostgreSQL
* SQLAlchemy
* Streamlit

---

## 🏗️ Architecture

```
CSV Data Source
      ↓
ETL Pipeline (Python)
      ↓
PostgreSQL Database
      ↓
Insight Worker (Auto Update)
      ↓
Insights Table
      ↓
Streamlit Dashboard
```

---

## 🔄 Workflow

1. Add new data to `sales.csv`
2. Run ETL pipeline:

   ```
   python main.py
   ```
3. Start insight worker:

   ```
   python -m pipeline.insights_worker
   ```
4. Launch dashboard:

   ```
   streamlit run dashboard/app.py
   ```
5. Insights update automatically in real-time

---

## 📊 Key Features

* Automated ETL pipeline
* Data quality checks (missing values, duplicates)
* PostgreSQL integration
* Real-time insight generation
* Interactive dashboard
* Scalable and modular design

---

## 📈 Example Insights

* Total Revenue
* Total Orders
* Average Order Value
* Top Product
* Top Category

---

## 📂 Project Structure

```
automated-data-insight-pipeline/
│
├── pipeline/        # ETL & insight logic
├── dashboard/       # Streamlit app
├── data/            # Input data
├── sql/             # Database scripts
├── main.py          # ETL runner
├── config.py        # Database configuration
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run ETL pipeline

```
python main.py
```

### 3. Run insight worker

```
python -m pipeline.insights_worker
```

### 4. Run dashboard

```
streamlit run dashboard/app.py
```

---

## 🎯 Outcome

This project demonstrates a **production-style automated data system** that:

* Processes data efficiently
* Updates insights automatically
* Provides real-time analytics

---

## 🔥 Future Enhancements

* AI-generated insights
* Anomaly detection
* Cloud deployment (AWS/GCP)
* API layer using FastAPI

---

## 👨‍💻 Author

**Sashank Panala**
