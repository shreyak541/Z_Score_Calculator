# Z-Score Calculator

This Python script calculates the **z-score** of a given data point using the mean and standard deviation of a dataset.

---

## Formula Used

$z = \frac{x - \mu}{\sigma}$  

Where:

- `x` = Data point  
- `μ` = Mean of the dataset  
- `σ` = Standard deviation of the dataset

> If σ = 0, the script returns an error message (since division by zero is undefined).

---

## What It Does

- Accepts:
  - A data point (`x`)
  - Mean (`μ`)
  - Standard deviation (`σ`)
- Calculates the **z-score**
- Returns an error if standard deviation is zero

---

## How to Run

Save the script as `zscore_calculator.py` and run:

```bash
python zscore_calculator.py
