# Customer Churn Prediction & Model Serialization

End-to-end telecom customer churn prediction project covering data cleaning, exploratory data analysis, model training, pickle serialization, a FastAPI prediction backend, and a web frontend.

## Work Done

### 1. Data Exploration & Preprocessing (`customer_churn.ipynb`)
- Loaded the Telco Customer Churn dataset (`WA_Fn-UseC_-Telco-Customer-Churn.csv`) and inspected shapes, data types, duplicates, and missing/blank values.
- Converted `TotalCharges` to numeric (`errors="coerce"`) and filled missing entries with `0`.
- Performed exploratory data analysis (count plots, box plots, and crosstabs) examining churn patterns across `Contract`, `tenure`, `MonthlyCharges`, `InternetService`, `PaymentMethod`, `OnlineSecurity`, `Partner`, and `Dependents`.
- Dropped `customerID`, mapped `Churn` (`Yes` -> `1`, `No` -> `0`), and one-hot encoded categorical features using `pd.get_dummies(..., drop_first=True, dtype=int)`.
- Split the dataset into 80% training and 20% test sets (`random_state=42`) and standardized features with `StandardScaler`.

### 2. Model Training & Evaluation (`customer_churn.ipynb`)
Trained and evaluated four classification models using accuracy, precision, recall, F1 score, and confusion matrices:
- **Logistic Regression** (trained on scaled features)
- **Decision Tree** (`DecisionTreeClassifier`)
- **Random Forest** (`RandomForestClassifier`)
- **XGBoost** (`XGBClassifier`)

### 3. Model Serialization
Serialized the trained Logistic Regression pipeline artifacts with `pickle`:
- `churn_model.pkl` — trained `LogisticRegression` model
- `scaler.pkl` — fitted `StandardScaler`
- `features.pkl` — ordered list of training feature column names

### 4. FastAPI Backend (`app.py`)
- Loads `churn_model.pkl`, `scaler.pkl`, and `features.pkl` on startup.
- Defines a `CustomerInput` Pydantic model for the 19 customer input fields.
- Exposes `POST /predict`, which converts incoming JSON into a DataFrame, applies `pd.Categorical` with known category levels, one-hot encodes and reindexes columns to match `features.pkl`, scales inputs, and returns `{"prediction": 0 | 1, "churn": "No" | "Yes"}`.
- Mounts the `frontend/` directory at `/` via `StaticFiles`.

### 5. Web Frontend (`frontend/`)
- `frontend/index.html`, `frontend/style.css`, and `frontend/script.js` provide a responsive form grouped into **Customer profile**, **Services**, and **Account and billing**.
- Submits customer details to `/predict` and displays whether the customer is likely to churn.

## Project Structure

```text
.
├── WA_Fn-UseC_-Telco-Customer-Churn.csv
├── customer_churn.ipynb
├── churn_model.pkl
├── scaler.pkl
├── features.pkl
├── app.py
└── frontend/
    ├── index.html
    ├── script.js
    └── style.css
```

## Running the App Locally

```bash
pip install fastapi uvicorn pandas scikit-learn pydantic
uvicorn app:app --host 0.0.0.0 --port 8000
```

Then open `http://localhost:8000` in your browser.
