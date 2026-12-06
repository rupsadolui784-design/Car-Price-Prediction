
# Car Price Prediction using XGBoost

## Project Overview
This project predicts the resale price of used cars using Machine Learning.

It uses an XGBoost Regressor with feature engineering and a price-ratio prediction approach to estimate the selling price.

## Machine Learning Approach
- Data preprocessing
- Feature engineering
- Brand categorization
- Target transformation using price ratio
- XGBoost Regression
- Model evaluation and visualization

## Model Performance

| Metric | Score |
|---|---:|
| MAE | 0.4527 |
| RMSE | 0.7021 |
| R² Score | 0.9786 |
| MAPE | 12.49% |

*Results are from the current test split.*

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Jupyter Notebook

## Project Structure
- `Car_Price_Prediction.ipynb` – Model development and evaluation
- `model3.pkl` – Trained XGBoost model
- `columns3.pkl` – Model feature columns

## How to Run
1. Clone this repository.
2. Install the required libraries using `pip install -r requirements.txt`.
3. Open the Jupyter Notebook.
4. Run the notebook cells.

## Future Improvements
- Develop an interactive web application.
- Improve model generalization.
- Test the model on additional used-car datasets.
