# Car Price Prediction using XGBoost

## Project Overview
This project predicts the resale price of used cars using Machine Learning.

It uses an XGBoost Regressor with feature engineering and a price-ratio prediction approach to estimate the selling price.

The project also includes an interactive Streamlit web application where users can enter vehicle details and receive resale price predictions.

## Machine Learning Approach
- Data preprocessing
- Feature engineering
- Brand categorization
- Target transformation using price ratio
- XGBoost Regression
- Model evaluation and visualization

## Web Application Features
- Interactive car detail input form
- Brand-based vehicle categorization
- Brand-specific minimum price selection
- Resale price prediction
- Estimated price range visualization
- Car brand images and interactive dashboard

**Note:** The application supports manufacturing years from 2003 to 2018, matching the dataset's training range.

## Model Performance

| Metric | Score |
|---|---:|
| MAE | 0.4490 |
| RMSE | 0.6992 |
| R² Score | 0.9788 |
| MAPE | 12.26% |

*Results are from the current test split.*

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Streamlit
- Requests
- Streamlit-Lottie
- Jupyter Notebook

## Project Structure
- `Car_Price_Prediction.ipynb` – Model development, training and evaluation
- `car.py` – Interactive Streamlit web application
- `model3.pkl` – Trained XGBoost model
- `columns3.pkl` – Model feature columns
- `requirements.txt` – Project dependencies

## How to Run

1. Clone this repository.
2. Install the required libraries:

   `pip install -r requirements.txt`

3. Run the Streamlit application:

   `streamlit run car.py`

4. Open the local URL displayed in the terminal.

## Future Improvements
- Improve model generalization.
- Test the model on additional used-car datasets.
- Explore additional features to improve prediction accuracy.
- Deploy the application online.
