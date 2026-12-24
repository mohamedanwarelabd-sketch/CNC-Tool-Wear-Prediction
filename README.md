# CNC Lathe Tool Flank Wear Prediction

## Project Overview
This project predicts CNC lathe tool flank wear using
machine learning and machining parameters.

## Dataset
Source: Kaggle

https://www.kaggle.com/datasets/drganeshkumars/flank-wear-of-cnc-lathe-tool-insert-dataset

License: Unknown

## Features
- Feed Rate
- Depth of Cut
- Spindle Speed

## Target
Flank Wear

## Technologies
- Python
- Pandas
- SQLite
- Matplotlib
- Seaborn
- Scikit-learn

## Models
- DummyRegressor
- LinearRegression
- DecisionTreeRegressor

## Results
Linear Regression achieved:
- Test MAE: 0.00893
- Test RMSE: 0.03112
- Test R2: 0.99757

## How to Run
1. Open the notebook in Google Colab.
2. Upload the original dataset.
3. Run the cells in order.

## Limitations
Linear Regression may predict negative wear values.