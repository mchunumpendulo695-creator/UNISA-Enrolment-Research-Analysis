"""
UNISA Enrolment, Graduation & Research Performance Analysis
-----------------------------------------------------------
Part 1  Enrolment trend analysis (Pandas)
Part 2  College graduation-rate and enrolment-graduation gap analysis
Part 3  Research performance (Masters / PhD graduates, publications)
Part 4  Linear Regression forecast of total enrolment

Run from the repository root:
    python python/Unisa_analysis.py

Charts are saved to /charts and a text summary to /results/summary.txt.
"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# ----------------------------- Settings ---------------------------------
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "Data"
CHART_DIR = ROOT / "charts"
RESULTS_DIR = ROOT / "results"

ENROLMENT_FILE = "UNISA_Enrolments_Tidy.xlsx"
GRADUATION_FILE = "UNISA_Graduations_Tidy.xlsx"
PUBLICATION_FILE = "Unisa_publication.xlsx"
RESEARCH_GRAD_FILE = "Unisa M and D graduates.xlsx"

ENR_COL = "Unisa Enrolment Total"
COLLEGE_YEAR = 2022      # year used for the college comparison
PREDICT_YEAR = None      # None = predict the year after the last year in the data
SHOW_PLOTS = False       # set True to open the charts on screen

REPORT = []


def log(message=""):
    """Print a line and keep it for results/summary.txt."""
    print(message)
    REPORT.append(str(message))


def load_excel(filename):
    path = DATA_DIR / filename
    if not path.exists():
        sys.exit(f"Missing data file: {path}\n"
                 "Place your Excel files in the 'Data' folder (see README).")
    return pd.read_excel(path)


def save_chart(fig, name):
    CHART_DIR.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(CHART_DIR / name, dpi=150)
    if SHOW_PLOTS:
        plt.show()
    plt.close(fig)


# ------------------------- Part 1: Enrolment trend -----------------------
def enrolment_analysis():
    log("=" * 60)
    log("PART 1 - UNISA TOTAL ENROLMENT TREND")
    log("=" * 60)

    df = load_excel(ENROLMENT_FILE)
    enr = df[["Year", ENR_COL]].drop_duplicates()
    dropped = int(enr.isna().any(axis=1).sum())
    enr = enr.dropna().copy()
    enr["Year"] = enr["Year"].astype(int)
    enr = enr.sort_values("Year").reset_index(drop=True)
    log(f"Rows dropped because of missing values: {dropped}")

    enr["Change"] = enr[ENR_COL].diff()
    enr["Change (%)"] = enr[ENR_COL].pct_change() * 100
    log(enr.round(2).to_string(index=False))
    log()

    high = enr.loc[enr[ENR_COL].idxmax()]
    low = enr.loc[enr[ENR_COL].idxmin()]
    log(f"Highest enrolment year: {int(high['Year'])} ({high[ENR_COL]:,.0f})")
    log(f"Lowest enrolment year:  {int(low['Year'])} ({low[ENR_COL]:,.0f})")
    log(f"Average annual enrolment: {enr[ENR_COL].mean():,.0f}")
    log()

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(enr["Year"], enr[ENR_COL], marker="o", color="tab:green")
    ax.set_title("UNISA Total Enrolment by Year")
    ax.set_xlabel("Year")
    ax.set_ylabel("Enrolment")
    ax.set_xticks(enr["Year"])
    ax.grid(True, axis="y")
    save_chart(fig, "enrolment_trend.png")
    return enr


# ------------------------ Part 2: College comparison ---------------------
def college_analysis():
    log("=" * 60)
    log(f"PART 2 - GRADUATION RATE AND GAP BY COLLEGE ({COLLEGE_YEAR})")
    log("=" * 60)

    df = load_excel(GRADUATION_FILE)
    cols = ["College", "Year", "College Graduations", "College Enrolment"]
    d = df[df["Year"] == COLLEGE_YEAR][cols].dropna().copy()
    d = d[d["College Enrolment"] > 0]
    # "Occasional" students are not treated as a college: they are normally
    # not registered for a qualification, so a graduation rate is meaningless.
    d = d[d["College"].str.strip().str.upper() != "OCCASIONAL"]
    if d.empty:
        log(f"No usable college rows found for {COLLEGE_YEAR}.")
        return

    d["Graduation Rate (%)"] = d["College Graduations"] / d["College Enrolment"] * 100
    d["Enrolment-Graduation Gap"] = d["College Enrolment"] - d["College Graduations"]
    ranked = d.sort_values("Graduation Rate (%)", ascending=False).reset_index(drop=True)

    log("Ranking by graduation rate (highest to lowest):")
    for i, row in ranked.iterrows():
        log(f"{i + 1}. {row['College']} - {row['Graduation Rate (%)']:.2f}%")
    log()

    best, worst = ranked.iloc[0], ranked.iloc[-1]
    biggest_gap = d.loc[d["Enrolment-Graduation Gap"].idxmax()]
    log(f"Highest graduation rate: {best['College']} ({best['Graduation Rate (%)']:.2f}%)")
    log(f"Lowest graduation rate:  {worst['College']} ({worst['Graduation Rate (%)']:.2f}%)")
    log(f"Largest gap between enrolments and graduations (headcount): "
        f"{biggest_gap['College']} ({biggest_gap['Enrolment-Graduation Gap']:,.0f})")
    log()
    log(f"According to my analysis, {worst['College']} has the weakest graduation "
        f"rate, while {biggest_gap['College']} has the largest headcount gap "
        "(largely a size effect).")
    log()

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(ranked["College"][::-1], ranked["Graduation Rate (%)"][::-1], color="green")
    ax.set_title(f"Graduation Rate by College ({COLLEGE_YEAR})")
    ax.set_xlabel("Graduation rate (%)")
    ax.grid(True, axis="x")
    save_chart(fig, "Graduation_Rate_by_College.png")

    by_gap = d.sort_values("Enrolment-Graduation Gap")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(by_gap["College"], by_gap["Enrolment-Graduation Gap"], color="tab:blue")
    ax.set_title(f"Enrolment-Graduation Gap by College ({COLLEGE_YEAR})")
    ax.set_xlabel("Enrolments minus graduations (people)")
    ax.grid(True, axis="x")
    save_chart(fig, "graduation_gap_by_college.png")


# ------------------------ Part 3: Research performance -------------------
def research_analysis():
    log("=" * 60)
    log("PART 3 - RESEARCH PERFORMANCE")
    log("=" * 60)

    pub = load_excel(PUBLICATION_FILE)
    inst = pub["Institution"].astype(str).str.strip().str.upper()
    pub = pub[inst == "UNISA"][["Year", "Publications"]].dropna().sort_values("Year")
    log("UNISA research publications by year:")
    log(pub.to_string(index=False))
    log()

    if not pub.empty:
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(pub["Year"], pub["Publications"], marker="o", color="tab:purple")
        ax.set_title("UNISA Research Publications by Year")
        ax.set_xlabel("Year")
        ax.set_ylabel("Publications")
        ax.grid(True, axis="y")
        save_chart(fig, "publications_by_year.png")

    grads = load_excel(RESEARCH_GRAD_FILE)
    grads["Degree"] = grads["Degree"].astype(str).str.strip()   # fixes "Doctoral "

    for degree, label, colour in [("Masters", "Masters", "green"),
                                  ("Doctoral", "PhD", "tab:blue")]:
        d = (grads[grads["Degree"] == degree][["Year", "Graduates"]]
             .dropna().sort_values("Year").reset_index(drop=True))
        if d.empty:
            log(f"No rows found for degree '{degree}'.")
            continue

        d["Change"] = d["Graduates"].diff()
        d["Change (%)"] = d["Graduates"].pct_change() * 100
        log(f"{label} graduates:")
        log(d.round(2).to_string(index=False))

        top = d.loc[d["Graduates"].idxmax()]
        slope = np.polyfit(d["Year"], d["Graduates"], 1)[0]
        direction = "increasing" if slope > 0 else "decreasing"
        log(f"Highest {label} output: {int(top['Year'])} ({top['Graduates']:,.0f})")
        log(f"Average {label} graduates per year: {d['Graduates'].mean():,.0f}")
        log(f"Linear trend: {slope:+.1f} graduates per year ({direction})")
        log()

        fig, ax = plt.subplots(figsize=(8, 5))
        ax.plot(d["Year"], d["Graduates"], marker="o", color=colour)
        ax.set_title(f"{label} Graduates by Year")
        ax.set_xlabel("Year")
        ax.set_ylabel(f"{label} graduates")
        ax.grid(True, axis="y")
        save_chart(fig, f"{label.lower()}_graduates_by_year.png")


# ------------------------ Part 4: Linear Regression ----------------------
def enrolment_regression(enr):
    log("=" * 60)
    log("PART 4 - LINEAR REGRESSION FORECAST OF TOTAL ENROLMENT")
    log("=" * 60)

    X, y = enr[["Year"]], enr[ENR_COL]
    model = LinearRegression().fit(X, y)
    r2 = model.score(X, y)
    target = PREDICT_YEAR or int(enr["Year"].max()) + 1
    prediction = model.predict(pd.DataFrame({"Year": [target]}))[0]

    log(f"Trend: {model.coef_[0]:+,.0f} students per year")
    log(f"R-squared on the training data: {r2:.3f}")
    log(f"Predicted enrolment for {target}: {prediction:,.0f}")
    log()
    log(f"Reliability: year explains only {r2:.1%} of the variation across "
        f"{len(enr)} observations, so this forecast should not be used.")
    log()

    years = np.arange(enr["Year"].min(), target + 1)
    line = model.predict(pd.DataFrame({"Year": years}))
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(enr["Year"], y, color="tab:green", label="Actual enrolment", zorder=3)
    ax.plot(years, line, color="tab:blue", label="Regression line")
    ax.scatter([target], [prediction], color="red", marker="*", s=180,
               label=f"Prediction ({target})", zorder=4)
    ax.set_title("UNISA Enrolment: Actual vs Linear Regression")
    ax.set_xlabel("Year")
    ax.set_ylabel("Enrolment")
    ax.set_xticks(years)
    ax.grid(True, axis="y")
    ax.legend()
    save_chart(fig, "enrolment_regression.png")


def main():
    enr = enrolment_analysis()
    college_analysis()
    research_analysis()
    enrolment_regression(enr)

    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / "summary.txt").write_text("\n".join(REPORT), encoding="utf-8")
    print(f"\nDone. Charts saved to {CHART_DIR}, summary saved to {RESULTS_DIR / 'summary.txt'}")


if __name__ == "__main__":
    main()
