# 📈 Time Series Forecasting App (ARIMA + Prophet)

A simple and interactive **Time Series Forecasting Web App** built using **Python and Streamlit**. This app allows users to visualize time series data and generate forecasts using **ARIMA** and **Prophet** models.


## 🚀 Features

* 📊 Visualize time series data
* 🔮 Forecast future values using:

  * ARIMA (AutoRegressive Integrated Moving Average)
  * Prophet (by Meta)
* 🎛️ Adjustable ARIMA parameters (p, d, q)
* 📅 Select forecast horizon
* 📉 Compare actual vs predicted values
* ⚡ Clean and interactive UI using Streamlit


## 🛠️ Tech Stack

* **Python**
* **Streamlit** – UI framework
* **Statsmodels** – ARIMA model
* **Prophet** – Advanced forecasting
* **Pandas & NumPy** – Data handling
* **Matplotlib** – Visualization

## 📂 Project Structure

```
time-series-forecasting/
│
├── time_series_forecasting_app.py   # Main Streamlit App
├── requirements.txt                # Dependencies
└── README.md                       # Project Documentation
```


## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/time-series-forecasting.git
cd time-series-forecasting
```


### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:

```bash
pip install streamlit pandas numpy matplotlib statsmodels prophet
```


## ▶️ Run the App

```bash
python -m streamlit run time_series_forecasting_app.py
```

Then open:

```
http://localhost:8501
```


## 🧠 How It Works

### 🔹 ARIMA Model

1. Splits data into training and testing sets
2. Applies ARIMA(p, d, q) model
3. Forecasts future values
4. Evaluates using Mean Squared Error

### 🔹 Prophet Model

1. Converts data into Prophet format (`ds`, `y`)
2. Fits forecasting model
3. Generates future dataframe
4. Visualizes trend and seasonality


## 📊 Dataset

* Uses built-in **AirPassengers dataset**
* Monthly airline passenger data from 1949–1960


## ⚠️ Notes

* Prophet installation may fail on some systems → use:

  ```bash
  pip install prophet
  ```

  or:

  ```bash
  conda install -c conda-forge prophet
  ```

* If Streamlit command doesn’t work:

  ```bash
  python -m streamlit run time_series_forecasting_app.py
  ```


## 🔮 Future Improvements

* Upload custom dataset feature
* Add LSTM deep learning model
* Deploy app online (Streamlit Cloud)
* Add evaluation metrics dashboard
* Improve UI/UX


## 🤝 Contributing

Feel free to fork this repository and submit pull requests.


## 📜 License

This project is licensed under the MIT License.


## 👨‍💻 Author

Pratham Dodhiwala
GitHub: https://github.com/PrathamDodhiwala


## ⭐ Support

If you found this useful, please ⭐ the repository!
