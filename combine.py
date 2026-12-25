import os
import sys
import pandas as pd
import matplotlib
# Use Agg backend temporarily so matplotlib doesn't hang waiting for a GUI window
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

print("STEP 1: Current working directory ->", os.getcwd())
print("STEP 2: Reading CSV...")
data = pd.read_csv("data/combined_air_quality.csv")
print("STEP 3: Rows loaded ->", len(data))

data["datetimeLocal"] = pd.to_datetime(data["datetimeLocal"])
data = data.dropna(subset=["value", "datetimeLocal"])
print("STEP 4: Rows after dropna ->", len(data))

data["Month"] = data["datetimeLocal"].dt.month
data["Date"] = data["datetimeLocal"].dt.date
data["Day"] = data["datetimeLocal"].dt.day

monthly_average = data.groupby("Month")["value"].mean()
daily_average = data.groupby("Date")["value"].mean()

os.makedirs("graphs", exist_ok=True)
os.makedirs("analysis_results", exist_ok=True)

pdf_path = os.path.abspath("analysis_results/air_quality_report.pdf")
print("STEP 5: Opening PDF at ->", pdf_path)

with PdfPages(pdf_path) as pdf:
    # 1. Daily trend
    fig1 = plt.figure(figsize=(12, 5))
    plt.plot(daily_average.index, daily_average.values)
    plt.title("Daily PM2.5 Concentration")
    plt.xlabel("Date")
    plt.ylabel("PM2.5 (µg/m³)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("graphs/daily_trend.png")
    pdf.savefig(fig1)
    plt.close(fig1)
    print("STEP 6: Saved plot 1/5")

    # 2. Monthly average
    fig2 = plt.figure(figsize=(10, 5))
    monthly_average.plot(kind="bar")
    plt.title("Monthly Average PM2.5")
    plt.xlabel("Month")
    plt.ylabel("PM2.5 (µg/m³)")
    plt.tight_layout()
    plt.savefig("graphs/monthly_average.png")
    pdf.savefig(fig2)
    plt.close(fig2)
    print("STEP 7: Saved plot 2/5")

    # 3. Distribution histogram
    fig3 = plt.figure(figsize=(10, 5))
    plt.hist(data["value"], bins=30, edgecolor="black")
    plt.title("Distribution of PM2.5 Readings")
    plt.xlabel("PM2.5 (µg/m³)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("graphs/distribution.png")
    pdf.savefig(fig3)
    plt.close(fig3)
    print("STEP 8: Saved plot 3/5")

    # 4. Boxplot
    fig4 = plt.figure(figsize=(8, 5))
    sns.boxplot(x=data["value"])
    plt.title("PM2.5 Concentration Variation")
    plt.xlabel("PM2.5 (µg/m³)")
    plt.tight_layout()
    plt.savefig("graphs/boxplot.png")
    pdf.savefig(fig4)
    plt.close(fig4)
    print("STEP 9: Saved plot 4/5")

    # 5. Heatmap
    heatmap_data = data.pivot_table(
        index="Month",
        columns="Day",
        values="value",
        aggfunc="mean"
    )
    fig5 = plt.figure(figsize=(15, 6))
    sns.heatmap(heatmap_data, cmap="YlOrRd")
    plt.title("Daily PM2.5 Heatmap")
    plt.xlabel("Day of Month")
    plt.ylabel("Month")
    plt.tight_layout()
    plt.savefig("graphs/heatmap.png")
    pdf.savefig(fig5)
    plt.close(fig5)
    print("STEP 10: Saved plot 5/5")

print("\nPDF SAVED AT:", pdf_path)
print("File exists on disk:", os.path.exists(pdf_path))
