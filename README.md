# Car Price Prediction using XGBoost

## 📌 Project Overview

This project uses Machine Learning to predict the resale price of used cars based on various vehicle attributes.

It uses an **XGBoost Regressor** with feature engineering, brand categorization, and a price-ratio prediction approach to estimate the selling price.

The project also includes an interactive **Streamlit web application** that allows users to enter vehicle details and obtain estimated resale prices.

## 🧠 Machine Learning Approach

The model development process involves:

- Data preprocessing and cleaning
- Exploratory data analysis
- Feature engineering
- Vehicle brand segmentation
- Target transformation using price ratio
- XGBoost regression
- Model evaluation and residual analysis

### Feature Engineering

Additional features created to improve model performance include:

- Vehicle Age
- Age Squared
- Price per Year
- Kilometres per Year
- Log Present Price
- Kilometres per Price
- Luxury Age
- Age × Kilometres
- Kilometres × Present Price

### Target Transformation

Instead of directly predicting the selling price, the model predicts the **Price Ratio**:

`Price Ratio = Selling Price / Present Price`

The predicted ratio is multiplied by the present price to estimate the resale value.

## 📊 Model Performance

The model was evaluated using a train-test split (80:20) with `random_state=42`.

| Evaluation Metric | Score |
|---|---:|
| MAE | 0.4490 |
| RMSE | 0.6992 |
| R² Score | 0.9788 |
| MAPE | 12.26% |
| Median Absolute Error | 0.1586 |
| Explained Variance | 0.9793 |
| Maximum Error | 2.1459 |

*Evaluation results are from the current test split. Error metrics are measured in the target's price-ratio scale.*

## 🌐 Streamlit Web Application

The project includes an interactive application with features such as:

- Vehicle brand selection
- Brand-based vehicle categorization
- Brand-specific minimum present-price selection
- Vehicle detail input
- Resale price prediction
- Estimated price range display
- Interactive visual elements and car images

**Supported manufacturing years:** 2003–2018, matching the dataset's training range.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Streamlit
- Jupyter Notebook

## 📁 Project Structure

- `car_prediction.ipynb` – Data preprocessing, feature engineering, model training, evaluation and visualizations.
- `car.py` – Interactive Streamlit application.
- `model3.pkl` – Trained XGBoost model.
- `columns3.pkl` – Model feature columns.
- `requirements.txt` – Required Python libraries.
- `.gitignore` – Specifies files and folders Git should ignore.
- `car data.csv` – Dataset used for training and evaluating the model.

## ⚙️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/rupsadolui784-design/Car-Price-Prediction.git
```

### 2. Navigate to the Project Folder

```bash
cd Car-Price-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run car.py
```

### 5. Open the Application

Open the local URL displayed in your terminal.

## 🚀 Future Improvements

- Improve model generalization.
- Evaluate performance on additional used-car datasets.
- Explore additional vehicle-related features.
- Deploy the application online.
