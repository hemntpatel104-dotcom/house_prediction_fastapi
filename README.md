# 🏡 House Price Prediction API

### Machine Learning | Python | FastAPI | Scikit-learn | REST API

A Machine Learning-powered REST API that predicts house prices using a trained **Random Forest Regression model** on the California Housing Dataset.

This project demonstrates the practical implementation of a complete Machine Learning workflow — from dataset exploration and model training to model serialization and real-time predictions through a FastAPI backend.

The primary goal was to understand how trained Machine Learning models can be integrated into backend applications and exposed through RESTful APIs.

---

## 🚀 Project Overview

Machine Learning models are often developed and tested in notebooks. However, deploying these models into applications requires integrating them with backend systems.

This project bridges that gap by combining:

- Machine Learning for house price prediction.
- Random Forest Regression for predictive modeling.
- Joblib for saving and loading trained model artifacts.
- FastAPI for building RESTful API endpoints.
- Swagger UI for interactive API testing.

The application accepts housing-related input features and returns a predicted house price through an API endpoint.

## ✨ Key Features

- **Machine Learning Prediction:** Uses a trained Random Forest Regressor.
- **California Housing Dataset:** Works with real-world housing data.
- **REST API:** Provides prediction functionality through FastAPI.
- **Model Serialization:** Saves and reuses trained models using Joblib.
- **Feature Management:** Maintains the feature information required by the model.
- **Interactive Documentation:** Supports API testing through Swagger UI.
- **Modular Architecture:** Separates model exploration, training, and API implementation.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Prediction algorithm |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Joblib | Model serialization |
| Uvicorn | ASGI server |
| Swagger UI | Interactive API documentation |

## 🧠 Machine Learning Workflow

The project follows a structured Machine Learning pipeline:

1. **Dataset Loading:** Uses the California Housing Dataset.
2. **Data Exploration:** Explores housing features and understands the dataset.
3. **Model Training:** Trains a Random Forest Regression model.
4. **Model Evaluation:** Evaluates model performance using Mean Absolute Error (MAE).
5. **Model Serialization:** Saves the trained model and related information using Joblib.
6. **API Integration:** Loads the saved model into the FastAPI application.
7. **Prediction:** Accepts input features and generates house price predictions.

## 📂 Project Structure

house_prediction_api/
│
├── screenshot/
│   └── swagger-ui.jpeg       # Swagger UI screenshot
│
├── main.py                   # FastAPI application
├── train.py                  # Model training
├── explore.py                # Dataset exploration
│
├── house_model_joblib        # Trained ML model
├── house_features_joblib     # Model feature information
├── house_mae_joblib          # Model evaluation metric
│
├── requirements.txt          # Project dependencies
├── .gitignore                # Git ignored files
└── README.md                 # Project documentation
```

### File Descriptions

| File | Description |
|---|---|
| `main.py` | Implements the FastAPI application and prediction functionality. |
| `train.py` | Handles Machine Learning model training and artifact generation. |
| `explore.py` | Performs dataset exploration and analysis. |
| `house_model_joblib` | Stores the trained Random Forest model. |
| `house_features_joblib` | Stores the feature information required for prediction. |
| `house_mae_joblib` | Stores the model's Mean Absolute Error. |

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/hemntpatel104-dotcom/house_prediction_fastapi.git
```

### 2. Navigate to the Project Directory

```bash
cd house_prediction_fastapi
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Generate Model Artifacts

The trained model artifacts are excluded from the Git repository to avoid committing large generated files.

Generate them locally by running:

```bash
python train.py
```

This generates the required model files used by the API.

### 7. Start the FastAPI Server

```bash
uvicorn main:app --reload
```

The application will start locally.

## 🌐 API Documentation

FastAPI automatically generates interactive API documentation.

Once the server is running, access:

| Resource | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| API Root | http://127.0.0.1:8000/ |

### Testing the API

1. Start the FastAPI server.
2. Open the Swagger UI URL in your browser.
3. Explore the available API endpoints.
4. Provide the required housing-related input features.
5. Execute the prediction request.
6. View the predicted house price in the API response.

## 📊 Model Information

| Parameter | Details |
|---|---|
| Dataset | California Housing Dataset |
| Problem Type | Regression |
| Algorithm | Random Forest Regressor |
| Framework | Scikit-learn |
| Evaluation Metric | Mean Absolute Error (MAE) |
| Model Persistence | Joblib |

## 💡 Technical Skills Demonstrated

Through this project, I gained practical experience in:

- Python programming and modular project development.
- Exploratory Data Analysis (EDA).
- Data handling using Pandas and NumPy.
- Supervised Machine Learning.
- Regression algorithms.
- Random Forest Regression.
- Model evaluation using MAE.
- Model serialization using Joblib.
- REST API development using FastAPI.
- Integrating Machine Learning models with backend applications.
- Python virtual environments and dependency management.
- Git and GitHub version control.

## 🎯 Key Learning Outcomes

This project helped me understand the practical transition from Machine Learning experimentation to backend integration.

Key takeaways:

- How to train and evaluate a Machine Learning model.
- How to save and reuse trained models.
- How to integrate Scikit-learn models into FastAPI applications.
- How REST APIs expose Machine Learning predictions.
- How to organize a Machine Learning project into modular components.

## 🔮 Future Improvements

Some improvements planned for future development:

- Comprehensive input validation and error handling.
- Automated testing using Pytest.
- Model performance optimization.
- Cloud deployment.
- Frontend integration for a better user experience.
- API performance and scalability improvements.

## 👨‍💻 About the Developer

**Hemant Patel**

B.Tech | Computer Science & Engineering (AI)

I am an aspiring Python Developer with a strong interest in Machine Learning, Data Science, Backend Development, and Generative AI.

I enjoy building practical projects that combine programming, Machine Learning, and software engineering to solve real-world problems.

Currently strengthening my skills in Python, SQL, Machine Learning, FastAPI, and exploring Generative AI.

### Connect With Me

- **GitHub:** [@hemntpatel104-dotcom](https://github.com/hemntpatel104-dotcom)
- **LinkedIn:** Connect with me on LinkedIn.

---

⭐ If you find this project useful or interesting, consider giving the repository a star!

**Built with Python, Machine Learning, and FastAPI.**

## 📸 Project Screenshots

### Swagger UI – Interactive API Documentation

The API provides interactive documentation through FastAPI's Swagger UI, allowing users to explore available endpoints, inspect request parameters, and test house price predictions.
![Swagger UI Screenshot](screenshot/swagger-ui.jpeg)

