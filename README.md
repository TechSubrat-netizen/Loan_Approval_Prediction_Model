# 💰 Loan Approval Prediction Web App

A machine learning-powered web application built with Streamlit that predicts whether a loan application will be approved based on applicant information.

## 📋 Overview

This project uses a **Logistic Regression** model trained on historical loan approval data to predict loan application outcomes. The app provides an interactive user interface where users can input their loan application details and receive instant predictions with confidence scores.

## ✨ Features

- **Interactive Web Interface**: Built with Streamlit for easy-to-use UI
- **Real-time Predictions**: Get instant loan approval predictions
- **Confidence Scores**: View approval probability percentages
- **Input Validation**: Comprehensive form with guided inputs
- **Model Accuracy**: ~80% accuracy on test data
- **Responsive Design**: Works on desktop and mobile devices
- **Detailed Results**: View confidence scores and prediction breakdown

## 🛠️ Technologies Used

- **Python 3.x**
- **Streamlit**: Web app framework
- **Scikit-learn**: Machine learning library
- **Joblib**: Model serialization
- **Pandas**: Data manipulation
- **NumPy**: Numerical computations

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. **Clone/Download the repository**
   ```bash
   cd Loan_approval_prediction
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   streamlit run app.py
   ```

The app will open in your default browser at `http://localhost:8501`

## 📊 Dataset

**File**: `LoanApprovalPrediction.csv`

**Features**:
- **Gender**: Male/Female
- **Married**: Yes/No
- **Dependents**: Number of dependents (0, 1, 2, 3+)
- **Education**: Graduate/Not Graduate
- **Self_Employed**: Yes/No
- **ApplicantIncome**: Monthly income in Rs
- **CoapplicantIncome**: Co-applicant monthly income in Rs
- **LoanAmount**: Loan amount in Rs
- **Loan_Amount_Term**: Duration in months
- **Credit_History**: 1 (Good) / 0 (Bad)
- **Property_Area**: Rural/Semiurban/Urban
- **Loan_Status**: 1 (Approved) / 0 (Rejected)

## 🤖 Model Details

- **Algorithm**: Logistic Regression
- **Framework**: Scikit-learn
- **Training Accuracy**: ~80%
- **Model File**: `loan_approval.pkl`
- **Preprocessing**: Label Encoding for categorical variables, Mean imputation for missing values

### Model Performance

The Logistic Regression model was selected after comparing with Random Forest Classifier based on accuracy metrics. Key preprocessing steps:

1. Label encoding for categorical features
2. Mean imputation for missing values
3. Feature scaling (implicit in Logistic Regression)

## 📁 Project Structure

```
Loan_approval_prediction/
├── app.py                              # Main Streamlit application
├── loan_approval_prediction_model.ipynb # Jupyter notebook with model training
├── loan_approval.pkl                   # Trained model (binary format)
├── LoanApprovalPrediction.csv         # Training dataset
├── requirements.txt                    # Python dependencies
└── README.md                           # This file
```

## 🚀 How to Use the App

1. **Launch the app** using the installation instructions above
2. **Fill in the application details**:
   - Personal Information (Gender, Marital Status, etc.)
   - Financial Information (Income, Loan Amount, etc.)
3. **Click "Predict Loan Approval"** button
4. **View Results**:
   - ✅ Approval status (Approved/Not Approved)
   - Approval/Rejection probability
   - Confidence score
   - Input summary

## 📝 Input Format Guide

| Field | Format | Example |
|-------|--------|---------|
| Gender | Male / Female | Male |
| Marital Status | Yes / No | Yes |
| Dependents | 0, 1, 2, 3+ | 2 |
| Education | Graduate / Not Graduate | Graduate |
| Self Employed | Yes / No | No |
| Applicant Income | Number (Rs) | 5000 |
| Co-applicant Income | Number (Rs) | 2000 |
| Loan Amount | Number (Rs) | 150000 |
| Loan Term | Number (months) | 360 |
| Credit History | Good (1.0) / Bad (0.0) | Good |
| Property Area | Rural / Semiurban / Urban | Urban |

## 🔍 Model Training Notebook

The `loan_approval_prediction_model.ipynb` Jupyter notebook contains:
- Data loading and exploration
- Exploratory Data Analysis (EDA)
- Data preprocessing
- Feature encoding
- Model training and evaluation
- Model comparison (Logistic Regression vs Random Forest)
- Model serialization with Joblib

## ⚠️ Disclaimer

This application is a **prediction tool** and should not be used as the sole basis for loan approval decisions. Actual loan decisions should involve:
- Comprehensive financial analysis
- Credit evaluation
- Collateral assessment
- Professional financial advisor review
- Lender's policy compliance

## 📈 Predictions Interpretation

- **Approval Probability ≥ 70%**: Strong likelihood of approval
- **Approval Probability 50-70%**: Moderate likelihood of approval
- **Approval Probability < 50%**: Lower likelihood of approval

## 🐛 Troubleshooting

### "Error loading model"
- Ensure `loan_approval.pkl` is in the same directory as `app.py`
- Check that Joblib is installed: `pip install joblib`

### App crashes on prediction
- Verify all inputs are filled correctly
- Check that the model file is not corrupted
- Reinstall scikit-learn: `pip install --upgrade scikit-learn`

### Port already in use
- Kill the process using port 8501 or run: `streamlit run app.py --server.port 8502`

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the Jupyter notebook for model details
3. Verify all dependencies are installed correctly

## 📄 License

This project is provided as-is for educational and demonstration purposes.

## 🙏 Acknowledgments

- Model trained using publicly available loan approval dataset
- Built with Streamlit and Scikit-learn
- Designed for educational purposes

---

**Last Updated**: May 2026  
**Model Accuracy**: ~80%  
**App Status**: Ready for Production
