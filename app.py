
from fastapi.staticfiles import StaticFiles

import pandas as pd
import pickle

from fastapi import FastAPI
from pydantic import BaseModel

with open('churn_model.pkl','rb') as file:
  model=pickle.load(file)

with open('scaler.pkl','rb') as file:
  scaler=pickle.load(file)

with open('features.pkl','rb') as file:
  features=pickle.load(file)

app=FastAPI()

class CustomerInput(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float



categorical_columns = [
    'gender',
    'Partner',
    'Dependents',
    'PhoneService',
    'MultipleLines',
    'InternetService',
    'OnlineSecurity',
    'OnlineBackup',
    'DeviceProtection',
    'TechSupport',
    'StreamingTV',
    'StreamingMovies',
    'Contract',
    'PaperlessBilling',
    'PaymentMethod'
]

category_values = {
    'gender': ['Female', 'Male'],
    'Partner': ['No', 'Yes'],
    'Dependents': ['No', 'Yes'],
    'PhoneService': ['No', 'Yes'],
    'MultipleLines': ['No', 'No phone service', 'Yes'],
    'InternetService': ['DSL', 'Fiber optic', 'No'],
    'OnlineSecurity': ['No', 'No internet service', 'Yes'],
    'OnlineBackup': ['No', 'No internet service', 'Yes'],
    'DeviceProtection': ['No', 'No internet service', 'Yes'],
    'TechSupport': ['No', 'No internet service', 'Yes'],
    'StreamingTV': ['No', 'No internet service', 'Yes'],
    'StreamingMovies': ['No', 'No internet service', 'Yes'],
    'Contract': ['Month-to-month', 'One year', 'Two year'],
    'PaperlessBilling': ['No', 'Yes'],
    'PaymentMethod': [
        'Bank transfer (automatic)',
        'Credit card (automatic)',
        'Electronic check',
        'Mailed check'
    ]
}


@app.post("/predict")
def churn_prediction(customer: CustomerInput):
  input_df=pd.DataFrame([customer.model_dump()])
  
  for col in categorical_columns:
    input_df[col]=pd.Categorical(input_df[col], categories=category_values[col])
  
  encoded_input=pd.get_dummies(input_df, columns=categorical_columns,drop_first=True, dtype=int)
  
  encoded_input=encoded_input.reindex(columns=features, fill_value=0)

  scaled_input=scaler.transform(encoded_input)

  prediction=model.predict(scaled_input)[0]

  churn_result= "Yes" if prediction==1 else "No"
  

  return {
      "prediction": int(prediction),
      "churn" : churn_result
  }

app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
