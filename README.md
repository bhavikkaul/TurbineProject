# Turbine Project - Real-Time Power Prediction

A machine learning project for predicting turbine power output using real-time sensor data from wind/steam turbines. The project implements and compares linear and non-linear ML models to optimize power generation predictions.

## 🎯 Project Overview

This project analyzes turbine operational data and builds predictive models to forecast power generation (`BALCO_CPP540_U1_STG_GRS_PWR.MES`). The solution includes:

- **Linear Regression Models**: Baseline predictions with interpretable coefficients
- **Non-Linear Models**: Advanced ML algorithms for improved accuracy
- **Live Analytics Dashboard**: Streamlit-based interactive prediction interface
- **Comprehensive Comparisons**: Model performance metrics and visualizations

## 📊 Features

### Key Capabilities
- Real-time power predictions based on turbine sensor inputs
- Multiple ML model implementations for comparison
- Interactive web-based dashboard for live predictions
- Performance metrics: MAE, MSE, RMSE, R² Score
- Detailed model analysis and feature importance

### Input Parameters Tracked
- Turbine Speed
- Inlet Steam Temperature & Pressure
- Feedwater Flow
- Condenser Vacuum
- Total Spray Water Flow
- Axial Shift Measurements
- Boiler Temperature & Pressure

## 📁 Project Structure

```
TurbineProject-main/
├── app.py                              # Streamlit live analytics dashboard
├── linear.ipynb                        # Linear regression implementation
├── linear5.ipynb                       # Linear regression with 5 features
├── nonlinear1.ipynb                    # Non-linear model (initial)
├── nonlinear5.ipynb                    # Non-linear model optimized
├── ml_optimized_bearing_data.csv      # Training dataset
├── random_forest_power_model.pkl      # Pre-trained Random Forest model
├── linear_regression_accuracy_plot.png
├── linear_regression_expanded_results.png
├── model_comparison_mae.png           # MAE comparison visualization
├── model_comparison_r2.png            # R² score comparison
├── non_linear_comparison_mae.png
├── non_linear_comparison_r2.png
├── final_rf_accuracy_plot.png
└── README.md                           # Project documentation
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd TurbineProject-main

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Required Packages
```
pandas
numpy
scikit-learn
streamlit
joblib
matplotlib
```

## 📖 Usage

### Run Interactive Dashboard
```bash
streamlit run app.py
```

The Streamlit app provides:
- Live control sliders for all 10 turbine parameters
- Real-time power generation predictions
- Model performance insights
- Interactive visualization of sensor inputs

### Explore Model Development
Open and run the Jupyter notebooks:
- `linear.ipynb` - Linear regression baseline model
- `linear5.ipynb` - Linear model with optimized features
- `nonlinear1.ipynb` - Initial non-linear implementation
- `nonlinear5.ipynb` - Advanced non-linear model

## 📈 Models Implemented

### Linear Regression
- Simple, interpretable baseline model
- Feature coefficients analysis
- Baseline performance metrics

### Non-Linear Models
- Decision Trees
- Random Forest (Primary production model)
- Ensemble methods for improved predictions
- Better capture of complex turbine dynamics

## 📊 Model Performance

The project includes detailed comparisons:
- **Accuracy Plots**: Model predictions vs. actual values
- **MAE Comparison**: Mean Absolute Error across models
- **R² Scores**: Model fit quality comparison
- **Cross-validation Results**: Generalization performance

## 🔧 Data

### Dataset: `ml_optimized_bearing_data.csv`
- Optimized bearing sensor measurements
- 10 input features
- 1 target variable (power output)
- Real operational data from turbine systems

## 📝 Model Details

### Features Used
1. Turbine_Speed
2. Inlet_Steam_Temp_Avg
3. Inlet_Steam_Pres_Avg
4. Feedwater_Flow_Avg
5. BALCO_CPP540_U1_CONDENSER_VACUUM.MES
6. Total_Spray_Water_Flow
7. BALCO_CPP540_U1_STG_AXIAL_SHIFT1.MES
8. BALCO_CPP540_U1_STG_AXIAL_SHIFT2.MES
9. Boiler_Main_Steam_Temp_Avg
10. BALCO_CPP540_U1_BLR_MAIN_STM_PRES-A.MES

### Target Variable
- `BALCO_CPP540_U1_STG_GRS_PWR.MES` (Turbine Power Output)

## 🎓 Key Findings

- Non-linear models outperform linear baselines
- Random Forest provides the best balance of accuracy and stability
- Feature importance analysis reveals critical operational parameters
- Real-time predictions enable proactive turbine optimization

## 🛠️ Development Notes

- Model trained on 80/20 train-test split
- Random state set to 42 for reproducibility
- Feature scaling applied where necessary
- Cross-validation used for model validation

## 📜 License

[Add your license here]

## 👥 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## ✉️ Contact

For questions or inquiries about this project, please reach out.

---

**Status**: Active Development  
**Last Updated**: February 2026
