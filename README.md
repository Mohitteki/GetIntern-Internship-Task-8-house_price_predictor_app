# California House Price Predictor (Interactive ML Web App)

- **Author:** Teki Mohit Sai Tulasi
- **Program:** GetIntern.in 8-Week Practical Data Science & ML Internship
- **Week 8 Final Capstone:** Interactive ML Web App & Cloud Deployment

## Live App
**https://getintern-internship-task-8-housepricepredictorapp-mjdp9qixhpc.streamlit.app/**

The app is deployed on **Streamlit Community Cloud** and can be used directly in a browser with no login. If it shows a "this app has gone to sleep" screen, click **Yes, get this app back up!** and wait a minute.

## App Screenshot
![Streamlit app screenshot](app_screenshot.png)

## Project Overview
This project turns the Random Forest regression model from Week 7 into a live, interactive web app. A user picks a location preset, adjusts sliders for the neighborhood's features, and instantly sees the estimated median house value.

The work covers three steps:
1. **Model serialization:** the trained model is saved with `joblib.dump(model, "model.pkl")`.
2. **Interactive Streamlit UI:** a short `app.py` with a dropdown and sliders that shows a real-time prediction.
3. **Public cloud deployment:** the app is hosted on Streamlit Community Cloud straight from this GitHub repository.

## Features
- **Location preset dropdown:** Custom, San Francisco, Los Angeles, San Diego, Sacramento or Fresno. Choosing a city moves the latitude and longitude sliders to it.
- **Eight input controls:** median income, house age, average rooms, average bedrooms, population, average occupancy, latitude and longitude.
- **Real-time prediction:** the estimated price updates every time an input changes, with no button to press.
- **Fast loading:** the model is loaded once and cached with `st.cache_resource`.

## Model Details
| Item | Value |
|:-----|:------|
| Algorithm | `RandomForestRegressor` (scikit-learn) |
| Settings | `n_estimators=100`, `max_depth=15`, `min_samples_leaf=3`, `random_state=42` |
| Dataset | California Housing (`fetch_california_housing`), 20,640 neighborhoods |
| Split | 80/20 with `random_state=42` (16,512 train, 4,128 test) |
| Target | `MedHouseVal`, median house value in $100,000s |
| **Test MAE** | **$33,139** |
| **Test R²** | **0.8012** |
| Saved model | `model.pkl`, 9.6 MB, compressed with `joblib` (`compress=3`) |
| scikit-learn version | 1.6.1 (pinned in `requirements.txt`) |

**Why limit the forest's size?** A fully grown 100-tree forest saves to about 150 MB, which is too large for GitHub's web upload. Limiting `max_depth` to 15 and `min_samples_leaf` to 3 and compressing the file gives a 9.6 MB model with almost the same accuracy as the Week 7 model (R² 0.8012 vs 0.8051).

### Input Features
| Feature | Meaning | Slider range |
|:--------|:--------|:-------------|
| `MedInc` | Median income, in $10,000s | 0.5 to 15 |
| `HouseAge` | Median house age, in years | 1 to 52 |
| `AveRooms` | Average rooms per household | 1 to 10 |
| `AveBedrms` | Average bedrooms per household | 0.5 to 3 |
| `Population` | Neighborhood population | 3 to 5,000 |
| `AveOccup` | Average household occupancy | 1 to 6 |
| `Latitude` | Location (north-south) | 32.5 to 42 |
| `Longitude` | Location (east-west) | -124.4 to -114.3 |

### Example Prediction
Inputs: San Francisco, median income $85,000 (8.5), house age 25, 6.5 rooms, 1.0 bedrooms, population 1,200, occupancy 2.8.
Estimated median house value: **about $450,072**.

## Repository Contents
| File | Description |
|:-----|:------------|
| `app.py` | Streamlit web app |
| `model.pkl` | Serialized Random Forest model |
| `requirements.txt` | Python packages needed to run the app |
| `house_price_model_training.ipynb` | Notebook that trains, evaluates and saves the model and writes `app.py` and `requirements.txt` |
| `app_screenshot.png` | Screenshot of the working app |
| `README.md` | Project documentation |

## Run Locally
```bash
# 1. Clone the repository
git clone https://github.com/Mohitteki/GetIntern-Internship-Task-8-house_price_predictor_app.git
cd GetIntern-Internship-Task-8-house_price_predictor_app

# 2. Install the requirements
pip install -r requirements.txt

# 3. Start the app
streamlit run app.py
```
The app opens in your browser at `http://localhost:8501`.

## Retrain the Model (optional)
Open `house_price_model_training.ipynb` in Jupyter or Google Colab and run all cells. This trains the Random Forest, prints the MAE and R², saves `model.pkl` and regenerates `app.py` and `requirements.txt`. Use the same scikit-learn version as in `requirements.txt` (1.6.1), because a saved model can fail to load under a different version.

## Deployment Notes
- Hosted on Streamlit Community Cloud with the main file set to `app.py`.
- The app runs on Python 3.12, which has ready-made packages for the pinned scikit-learn version.
- Streamlit installs the packages listed in `requirements.txt` when the app is built.

## Limitations
- The model is trained on **1990 census data**, so the estimates are not current market prices.
- House prices in the dataset are **capped at $500,000**, so very expensive areas are underestimated.
- Each training row is a **neighborhood average**, not a single house, so the prediction describes a typical home in the area.

## Tech Stack
Python 3, scikit-learn, pandas, NumPy, joblib, Streamlit, Streamlit Community Cloud, GitHub
