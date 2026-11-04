# Mental Health Prediction Using Machine Learning

A Machine Learning-based application that predicts an individual's mental health score based on various lifestyle, personal, and stress-related factors. The project uses multiple machine learning algorithms for model experimentation and comparison, with a trained Random Forest model integrated into an interactive Streamlit web application.

The application allows users to enter relevant information and receive an estimated mental health score along with an indicative assessment.

## Project Overview

Mental health is influenced by several factors, including work pressure, financial stress, sleep patterns, study habits, family history, and overall happiness.

This project explores how machine learning can identify patterns in these factors and use them to estimate a mental health score.

The primary objective is to build an end-to-end machine learning workflow that covers:

- Data preprocessing and exploratory data analysis.
- Feature encoding and data transformation.
- Training and comparison of machine learning models.
- Selection and serialization of a trained Random Forest model.
- Development of an interactive prediction interface using Streamlit.

## Key Features

- **Machine Learning Model:** Uses a trained Random Forest model to generate predictions.
- **Multiple Model Experimentation:** Explores multiple machine learning algorithms and compares their performance.
- **Data Preprocessing:** Handles categorical feature encoding and feature scaling.
- **Interactive Web Application:** Provides a user-friendly interface built with Streamlit.
- **Real-Time Prediction:** Generates a predicted mental health score based on user inputs.
- **Categorical Assessment:** Displays an indicative assessment based on the predicted score.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Serialization | Joblib |
| Web Framework | Streamlit |
| Development Environment | Jupyter Notebook |

## Project Structure

```text
Mental-Health-Prediction/
│
├── Mental Health dataset.csv
│
├── Mental_Health_Prediction.ipynb
│
├── RandomForest.pkl
│
├── scaler.pkl
│
├── columns.pkl
│
├── app.py
│
└── README.md
```

### File Description

| File | Description |
|---|---|
| `Mental Health dataset.csv` | Dataset used for machine learning experimentation and model development. |
| `Mental_Health_Prediction.ipynb` | Jupyter Notebook containing data analysis, preprocessing, model training, and experimentation. |
| `RandomForest.pkl` | Serialized trained Random Forest model used for predictions. |
| `scaler.pkl` | Saved scaler used to transform input features. |
| `columns.pkl` | Stores the expected feature-column structure for consistent input preprocessing. |
| `app.py` | Streamlit application that collects user inputs and generates predictions. |

## Machine Learning Workflow

The project follows an end-to-end machine learning pipeline.

### 1. Data Collection

The project uses a mental health dataset containing information about different personal and lifestyle factors that may influence mental well-being.

### 2. Exploratory Data Analysis (EDA)

The dataset is explored to understand its structure, identify patterns, examine feature distributions, and understand relationships between different variables.

Data visualization and statistical analysis help understand the underlying dataset before model development.

### 3. Data Preprocessing

The dataset is prepared for machine learning by performing the required preprocessing operations.

Key preprocessing steps include:

- Handling categorical variables.
- Encoding categorical features into numerical representations.
- Preparing input features for model training.
- Applying feature scaling using StandardScaler.

### 4. Model Training and Evaluation

Multiple machine learning algorithms are explored and compared to identify a suitable predictive model.

The Random Forest model is selected for the deployed application.

The trained model is serialized using Joblib so that it can be reused without retraining whenever the application starts.

### 5. Model Deployment

The trained model is integrated into a Streamlit application.

The application loads three saved artifacts:

- `RandomForest.pkl` – trained prediction model.
- `scaler.pkl` – feature scaler.
- `columns.pkl` – expected input feature columns.

This ensures that user-provided data follows the same feature structure and scaling process used during model development.

### 6. Prediction and Result Generation

Users provide the following information through the Streamlit interface:

| Input Feature | Description |
|---|---|
| Age | User's age |
| Gender | Male, Female, or Other |
| Work Pressure | Work-related pressure level (1–10) |
| Sleep Hours | Average sleep hours per day |
| Study Hours | Average study hours per day |
| Financial Stress | Financial stress level (1–10) |
| Family History | Family history of mental illness |
| Happiness Level | Self-reported happiness level (1–10) |

After receiving the inputs, the application:

1. Converts the inputs into a Pandas DataFrame.
2. Applies one-hot encoding to categorical variables.
3. Aligns the encoded features with the saved training columns.
4. Applies the saved StandardScaler transformation.
5. Passes the processed data to the trained Random Forest model.
6. Displays the predicted mental health score.

### 7. Mental Health Score Interpretation

The application categorizes the predicted score into three indicative levels:

| Predicted Score | Assessment |
|---|---|
| Below 3 | Poor Mental Health Condition |
| 3 to below 6 | Moderate Mental Health Condition |
| 6 and above | Good Mental Health Condition |

These categories are application-defined interpretations of the model output, not clinically validated mental health assessments.

## Application Workflow

```mermaid
flowchart TD
    A[Start Streamlit Application] --> B[Load Trained Model]
    B --> C[Load Scaler and Feature Columns]
    C --> D[Collect User Inputs]
    D --> E[Create Input DataFrame]
    E --> F[One-Hot Encoding]
    F --> G[Feature Alignment]
    G --> H[Feature Scaling]
    H --> I[Random Forest Prediction]
    I --> J[Generate Mental Health Score]
    J --> K[Display Assessment]
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/ankan7703/Mental-Health-Prediction.git
```

### 2. Navigate to the Project Directory

```bash
cd Mental-Health-Prediction
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install streamlit pandas numpy scikit-learn joblib matplotlib seaborn
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser. If it does not open automatically, navigate to:

```text
http://localhost:8501
```

## How to Use the Application

1. Launch the application using Streamlit.
2. Enter your age and select your gender.
3. Provide your work pressure, sleep hours, and study hours.
4. Enter your financial stress and happiness levels.
5. Select whether there is a family history of mental illness.
6. Click the **Predict Mental Health Status** button.
7. View the predicted score and corresponding assessment.

## Future Improvements

Potential improvements to the project include:

- Adding more comprehensive model evaluation and performance metrics.
- Implementing additional machine learning algorithms for comparison.
- Improving the user interface and prediction result visualization.
- Adding explainable AI techniques such as SHAP to understand feature contributions.
- Improving model validation and generalization on unseen data.
- Deploying the application on a cloud platform.
- Incorporating appropriate privacy and data protection measures.

## Limitations and Disclaimer

This project is developed for educational and machine learning experimentation purposes.

The predicted score represents a model-generated estimate based on the available dataset and selected input features. It is not a medical diagnosis, psychological assessment, or substitute for professional mental health advice.

The model's predictions should not be used for clinical decision-making.

## Author

**Ankan Paul**

B.Tech in Information Technology | Machine Learning & Data Science Enthusiast

- GitHub: [ankan7703](https://github.com/ankan7703)
- Project Repository: [Mental Health Prediction](https://github.com/ankan7703/Mental-Health-Prediction)

---

If you find this project interesting, consider giving the repository a ⭐ on GitHub!

