# Stock Portfolio Performance Tracker

A beginner-friendly Python program that calculates the value and performance of stock holdings and saves a summary to CSV.

## What it does

For each holding, enter the ticker symbol, buy price per share, number of shares, and current price per share. The program calculates:

- Total amount invested
- Current market value
- Gain or loss
- Percentage gain or loss

It prints a portfolio summary and writes the individual holdings to `portfolio_summary.csv`.

## Project structure

```text
Datheon_Python_Programming_Internship/
├── README.md
└── portfolio.py
```

## Requirements

- Python 3
- No additional packages are required. The program uses Python's built-in `csv` module.

## Run the program

Open a terminal in this project folder and run:

```bash
python portfolio.py
```

On Windows, you can also use:

```powershell
py portfolio.py
```

Follow the prompts to enter each holding. Type `DONE` when you have finished. The generated `portfolio_summary.csv` will appear next to the script.

## Example calculation

If you buy 2 shares at 150 per share and the current price is 165:

- Invested: `150 × 2 = 300`
- Market value: `165 × 2 = 330`
- Gain: `330 − 300 = 30`
- Percentage gain: `(30 ÷ 300) × 100 = 10%`

## Price data

This version asks you to enter the current price; it does not fetch live market prices. The S&P 500 ticker CSV is not required by this version because the program does not read or validate ticker symbols against it.
