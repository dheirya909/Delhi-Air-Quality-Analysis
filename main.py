import os
from matplotlib.backends.backend_pdf import PdfPages
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

f = open("data/combined_air_quality.csv", "r")
data = pd.read_csv(f)
f.close()

data["datetimeLocal"] = pd.to_datetime(data["datetimeLocal"])
data = data.dropna(subset=["value", "datetimeLocal"])

data["Month"] = data["datetimeLocal"].dt.month
data["Date"] = data["datetimeLocal"].dt.date
data["Day"] = data["datetimeLocal"].dt.day

print("\nTOTAL READINGS:", len(data))

print("\nMEAN:", data["value"].mean())
print("MEDIAN:", data["value"].median())
print("MAXIMUM:", data["value"].max())
print("MINIMUM:", data["value"].min())
print("STANDARD DEVIATION:", data["value"].std())

monthly_average = data.groupby("Month")["value"].mean()
daily_average = data.groupby("Date")["value"].mean()

print("\nMONTHLY AVERAGES:")
print(monthly_average)

plt.figure(figsize=(12, 5))
plt.plot(daily_average.index, daily_average.values)
plt.title("Daily PM2.5 Concentration in Delhi")
plt.xlabel("Date")
plt.ylabel("PM2.5 (µg/m³)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/daily_trend.png")
plt.show()

plt.figure(figsize=(10, 5))
monthly_average.plot(kind="bar")
plt.title("Monthly Average PM2.5")
plt.xlabel("Month")
plt.ylabel("PM2.5 (µg/m³)")
plt.tight_layout()
plt.savefig("graphs/monthly_average.png")
plt.show()

plt.figure(figsize=(10, 5))
plt.hist(data["value"], bins=30, edgecolor="black")
plt.title("Distribution of PM2.5 Readings")
plt.xlabel("PM2.5 (µg/m³)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("graphs/distribution.png")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(x=data["value"])
plt.title("PM2.5 Concentration Variation")
plt.xlabel("PM2.5 (µg/m³)")
plt.tight_layout()
plt.savefig("graphs/boxplot.png")
plt.show()

heatmap_data = data.pivot_table(
    index="Month",
    columns="Day",
    values="value",
    aggfunc="mean"
)

plt.figure(figsize=(15, 6))
sns.heatmap(heatmap_data, cmap="YlOrRd")
plt.title("Daily PM2.5 Heatmap")
plt.xlabel("Day of Month")
plt.ylabel("Month")
plt.tight_layout()
plt.savefig("graphs/heatmap.png")
plt.show()
os.makedirs("analysis_results", exist_ok=True)

with PdfPages("analysis_results/air_quality_report.pdf") as pdf:
    for i in plt.get_fignums():
        figure = plt.figure(i)
        pdf.savefig(figure)

plt.show()

print("\nALL ANALYSIS COMPLETED!")
