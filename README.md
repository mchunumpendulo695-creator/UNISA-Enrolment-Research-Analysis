# 📊 UNISA Enrolment, Graduation & Research Performance Analysis

A Python data analysis project that examines University of South Africa (UNISA) enrolment trends, graduation rates across colleges, research performance, and a simple Linear Regression forecast of future enrolment, using **Python**, **Pandas**, **Scikit-learn** and **Matplotlib**.

> **Project context:** This is a course project from the Data Science course at Creative Minds Technologies AI. The brief set the four questions below. I wrote the original code and prepared the data. I used AI assistance to correct the analysis and draft the findings below.

---

## 📌 Objective

Use published UNISA statistics to answer four questions:

1. How has total UNISA enrolment changed over time, and what might it look like next year?
2. Which college has the biggest gap between enrolments and graduations?
3. What does the data say about UNISA's research performance (Masters and PhD graduates, publications)?
4. Can Linear Regression predict future enrolment, and how reliable is that prediction?

---

## 🗂️ Data

| File (in `Data/`) | Contents |
| ----------------- | -------- |
| `UNISA_Enrolments_Tidy.xlsx` | Total UNISA enrolment by year (2017–2022) |
| `UNISA_Graduations_Tidy.xlsx` | Enrolments and graduations by college and year |
| `Unisa_publication.xlsx` | Research publications by institution and year |
| `Unisa M and D graduates.xlsx` | Research Masters and Doctoral graduates by year |

**Source:** the exact source documents are not yet recorded, so treat the figures as unverified.

The Excel files are tidy versions I created by extracting the relevant tables from the source and reshaping them for analysis. The 2022 figures are provisional.

---

## 🔬 Method

| Step | What the code does |
| ---- | ------------------ |
| **1. Enrolment trend** | Builds a Year / Total Enrolment table, finds the highest and lowest years, and calculates year-on-year change, percentage change and the average. |
| **2. College comparison** | Calculates Graduation Rate = Graduations ÷ Enrolments × 100 for each college in 2022, ranks colleges and compares the rate with the headcount gap. |
| **3. Research performance** | Cleans and splits Masters and PhD data, finds the peak years, calculates year-on-year change, and fits a straight line to judge whether output is rising or falling. |
| **4. Linear Regression** | Trains `LinearRegression` with `X = Year` and `y = Total Enrolment`, reports R², and plots the actual values, the regression line and the prediction. |

Data cleaning: duplicate rows are removed, rows with missing values in the columns used are dropped (and counted, not filled with zeros), text such as `"Doctoral "` is stripped of stray whitespace, and rows with zero enrolment are excluded from rate calculations. "Occasional" students are excluded from the college comparison because they are normally not registered for a qualification.

---

## 📈 Results

| Question | Finding |
| -------- | ------- |
| Highest / lowest enrolment year | 2020 (392,050) / 2019 (342,797) |
| Average annual enrolment (2017–2022) | 359,675 |
| Predicted enrolment for 2023 | 364,405, not usable (R² = 0.015) |
| College with the lowest graduation rate (2022) | Accounting Sciences (9.94%) |
| College with the largest enrolment–graduation gap (2022) | Education (80,162) |
| Masters graduate trend (2010–2020) | Upward, about 48.5 more per year; uneven |
| PhD graduate trend (2010–2020) | Upward, about 31.2 more per year |

**Conclusion:** Accounting Sciences had the lowest graduation rate in 2022, while Education had the largest headcount gap, largely because of its size. Masters and PhD output rose over 2010–2020. Enrolment moved up and down from year to year, and a straight line cannot forecast it.

**Recommendation for further research:** investigate why research Masters output stayed below its 2016 peak of 655 until at least 2020, using student registrations and completion times. These data do not show the cause.

Charts are saved in [`charts/`](charts/).

---

## ⚠️ Limitations

1. **Small sample:** Enrolment has only six yearly observations (2017–2022), and the year explains about 1.5% of the variation, so the regression is not a usable forecast.
2. **Straight-line assumption:** Enrolment does not have to follow a straight line, and Linear Regression cannot capture sudden changes or reversals.
3. **Fractional figure:** Masters graduates for 2020 is 643.1, which cannot be a headcount. It may be a weighted output figure and needs checking against the source.
4. **Provisional data:** The 2022 figures are provisional and may be revised.
5. **Graduation rate is not a completion rate:** Graduations in a year come from students who enrolled in earlier years, so Graduations ÷ Enrolments only compares colleges roughly. It does not track a single cohort.
6. **Size effect:** A college with many students will show a large headcount gap even if its graduation rate is good, so rate and gap should be read together.

---

## 📁 Directory Structure

```
UNISA-Enrolment-Research-Analysis/
│
├── Data/
│   ├── UNISA_Enrolments_Tidy.xlsx
│   ├── UNISA_Graduations_Tidy.xlsx
│   ├── Unisa_publication.xlsx
│   └── Unisa M and D graduates.xlsx
│
├── python/
│   └── Unisa_analysis.py
│
├── charts/            (generated by the script)
├── results/
│   └── summary.txt    (generated by the script)
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## 🛠️ Technology Stack

- **Language:** Python
- **Data processing:** Pandas, NumPy
- **Machine learning:** Scikit-learn (Linear Regression)
- **Visualisation:** Matplotlib
- **Excel input:** OpenPyXL
- **Version control:** Git

---

## 🚀 Quickstart

```bash
git clone https://github.com/mchunumpendulo695-creator/UNISA-Enrolment-Research-Analysis.git
cd UNISA-Enrolment-Research-Analysis

python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
pip install -r requirements.txt

python python/Unisa_analysis.py
```

The script prints the results, saves the charts to `charts/` and writes a text summary to `results/summary.txt`. At the top of `python/Unisa_analysis.py` you can change the college year (`COLLEGE_YEAR`) and the year to predict (`PREDICT_YEAR`).

---

## 👤 Author

**Mpendulo Mchunu**: BSc Civil Engineering student, University of KwaZulu-Natal. Interested in data analysis and data science.
