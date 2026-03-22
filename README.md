# 🏅 Guardian Olympics ETL Pipeline

## Project Overview

This project demonstrates a basic **ETL (Extract, Transform, Load)** pipeline built using Python.
It extracts Olympic medalist data from *The Guardian* website, processes and cleans the dataset, and stores it in a structured format for analysis.

The goal of this project is to showcase fundamental data engineering concepts such as data extraction from web sources, transformation using pandas, and loading into usable formats.

---

## ⚙️ Tech Stack

* Python
* Pandas
* Requests
* Plotly

---

## 🔄 ETL Pipeline

### 1️⃣ Extract

* Fetches HTML data from The Guardian website using `requests`
* Parses tables using `pandas.read_html()`

### 2️⃣ Transform

* Removes unnecessary rows (e.g., totals row)
* Cleans missing values
* Converts data types (string → numeric)
* Reformats athlete names
  *(e.g., "LATYNINA, Larisa" → "Larisa LATYNINA")*

### 3️⃣ Load

* Saves the cleaned dataset into a CSV file (`outputfile.csv`)

---

## 📂 Project Structure

```
etl-guardian-olympics/
│
├── src/
│   └── extract_guardian_olympics.py
│
├── notebook/
│   └── extract_guardian_olympics.ipynb
│
├── data/
│   └── outputfile.csv
│
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone https://github.com/your-username/etl-guardian-olympics.git
cd etl-guardian-olympics
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the pipeline

```
python src/extract_guardian_olympics.py
```

---

## 📊 Sample Output

* Cleaned dataset of Olympic medalists
* Country-wise medal aggregation
* Ready for analysis and visualization

---

## 📈 Example Analysis

* Medal count by country
* Top athletes by total medals
* Visualizations using Plotly

---

## 🚀 Key Learnings

* Building a modular ETL pipeline
* Handling real-world web data
* Data cleaning and transformation techniques
* Working with pandas efficiently
* Structuring projects for GitHub

---

## 🔮 Future Improvements

* Add support for multiple data sources
* Automate pipeline execution (scheduler/cron)
* Store data in a database instead of CSV
* Add logging and error tracking

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork this repo and improve the pipeline.

---

## 📜 License

This project is for educational purposes.
