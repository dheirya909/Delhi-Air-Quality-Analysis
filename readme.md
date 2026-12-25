# Delhi Air Quality Analysis

A Python-based data analysis project exploring PM2.5 air quality readings from New Delhi.

## Overview

This project analyses air quality data to understand how PM2.5 concentrations vary over time. It uses Python for data processing, statistical analysis, and data visualization.

## Analysis

- Mean, median, minimum and maximum PM2.5 values
- Standard deviation
- Monthly average PM2.5 concentrations
- Daily PM2.5 trends
- Distribution of readings
- Box plot and heatmap visualizations

## Project Structure

```text
Delhi-Air-Quality-Analysis/
├── data/
├── graphs/
├── combine.py
├── main.py
├── requirements.txt
└── README.md
```

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## Setup

Clone the repository:

```bash
git clone https://github.com/dheirya909/Delhi-Air-Quality-Analysis.git
```

Install the required libraries:

```bash
python3 -m pip install -r requirements.txt
```

Run the analysis:

```bash
python3 main.py
```

## Data Source

Air quality data obtained from [OpenAQ](https://openaq.org/).

The analysis uses PM2.5 readings from a single monitoring location in New Delhi.

## Note

The results represent measurements from the selected monitoring location and should not be interpreted as citywide averages.