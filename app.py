import streamlit as st
import joblib
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# Set page config
st.set_page_config(page_title="Loan Approval Prediction", layout="wide")

# Title and description
st.title("💰 Loan Approval Prediction App")
st.markdown("Predict whether a loan application will be approved using machine learning")

# Load the model
@st.cache_resource
def load_model():
    try:
        model = joblib.load('loan_approval.pkl')
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()

if model is None:
    st.stop()

# Define the feature columns in the correct order
feature_columns = [
    'Gender', 'Married', 'Dependents', 'Education', 'Self_Employed',
    'ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term',
    'Credit_History', 'Property_Area'
]

# Create input form
st.sidebar.header("📋 Loan Application Details")

# Create columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Personal Information")
    
    gender = st.selectbox(
        "Gender",
        options=["Male", "Female"],
        help="Applicant's gender"
    )
    
    married = st.selectbox(
        "Marital Status",
        options=["No", "Yes"],
        help="Is the applicant married?"
    )
    
    dependents = st.selectbox(
        "Number of Dependents",
        options=["0", "1", "2", "3+"],
        help="Number of dependents"
    )
    
    education = st.selectbox(
        "Education Level",
        options=["Graduate", "Not Graduate"],
        help="Applicant's education level"
    )
    
    self_employed = st.selectbox(
        "Self Employed",
        options=["No", "Yes"],
        help="Is the applicant self-employed?"
    )
    
    property_area = st.selectbox(
        "Property Area",
        options=["Rural", "Semiurban", "Urban"],
        help="Area of the property"
    )

with col2:
    st.subheader("Financial Information")
    
    applicant_income = st.number_input(
        "Applicant Income (Monthly in Rs)",
        min_value=0,
        value=5000,
        step=100,
        help="Monthly income of the applicant"
    )
    
    coapplicant_income = st.number_input(
        "Co-applicant Income (Monthly in Rs)",
        min_value=0,
        value=0,
        step=100,
        help="Monthly income of co-applicant (if any)"
    )
    
    loan_amount = st.number_input(
        "Loan Amount (in Rs)",
        min_value=0,
        value=100000,
        step=10000,
        help="Total loan amount requested"
    )
    
    loan_term = st.number_input(
        "Loan Amount Term (in months)",
        min_value=12,
        value=360,
        step=12,
        help="Duration of the loan (months)"
    )
    
    credit_history = st.selectbox(
        "Credit History",
        options=["1.0 (Good)", "0.0 (Bad)"],
        help="Applicant's credit history (1=Good, 0=Bad)"
    )

# Prepare data for prediction
st.subheader("Prediction Result")

if st.button("🔍 Predict Loan Approval", key="predict_btn"):
    try:
        # Encode categorical variables
        gender_encoded = 1 if gender == "Male" else 0
        married_encoded = 1 if married == "Yes" else 0
        dependents_encoded = int(dependents.replace("+", ""))
        education_encoded = 1 if education == "Graduate" else 0
        self_employed_encoded = 1 if self_employed == "Yes" else 0
        
        # Property area encoding
        property_area_map = {"Rural": 0, "Semiurban": 2, "Urban": 1}
        property_area_encoded = property_area_map[property_area]
        
        # Credit history
        credit_history_encoded = float(credit_history.split("(")[0].strip())
        
        # Create feature array in the correct order
        features = np.array([
            gender_encoded,
            married_encoded,
            dependents_encoded,
            education_encoded,
            self_employed_encoded,
            applicant_income,
            coapplicant_income,
            loan_amount,
            loan_term,
            credit_history_encoded,
            property_area_encoded
        ]).reshape(1, -1)
        
        # Make prediction
        prediction = model.predict(features)[0]
        prediction_proba = model.predict_proba(features)[0]
        
        # Display results
        if prediction == 1:
            st.success("✅ **Loan Approved!**", icon="✅")
            st.metric("Approval Probability", f"{prediction_proba[1]:.2%}")
        else:
            st.error("❌ **Loan Not Approved**", icon="❌")
            st.metric("Rejection Probability", f"{prediction_proba[0]:.2%}")
        
        # Display detailed information
        st.info(
            f"""
            **Prediction Details:**
            - Confidence Score: {max(prediction_proba) * 100:.2f}%
            - Approval Probability: {prediction_proba[1]:.2%}
            - Rejection Probability: {prediction_proba[0]:.2%}
            """
        )
        
        # Display input summary
        with st.expander("📊 View Input Summary"):
            input_summary = {
                "Gender": gender,
                "Marital Status": married,
                "Dependents": dependents,
                "Education": education,
                "Self Employed": self_employed,
                "Applicant Income": f"Rs {applicant_income:,.0f}",
                "Co-applicant Income": f"Rs {coapplicant_income:,.0f}",
                "Loan Amount": f"Rs {loan_amount:,.0f}",
                "Loan Term": f"{loan_term} months",
                "Credit History": credit_history,
                "Property Area": property_area
            }
            
            for key, value in input_summary.items():
                st.write(f"**{key}:** {value}")
    
    except Exception as e:
        st.error(f"Error making prediction: {str(e)}")
        st.info("Please check your inputs and try again.")

# Footer
st.markdown("---")
st.markdown(
    """
    **About this App:**
    - Uses Logistic Regression model for prediction
    - Model trained on historical loan approval data
    - Accuracy: ~80%
    
    **Disclaimer:** This is a prediction tool and should not be used as the sole basis for loan decisions.
    """
)
