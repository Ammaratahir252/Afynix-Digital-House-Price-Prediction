# 🏠 Afynix Digital - House Price Prediction 🚀

This is my first internship project at **Afynix Digital**. It is an end-to-end Machine Learning web application designed to predict real estate prices based on various features like square footage, number of bathrooms, and location.

## 📺 Project Demo
The application features a clean web interface where users can input house details and receive an instant price estimation powered by a trained Machine Learning model.

## 🛠️ Tech Stack
- **Language:** Python
- **Web Framework:** Flask
- **Data Science:** Pandas, NumPy, Scikit-Learn
- **Tools:** Jupyter Notebook, VS Code, Git/GitHub
- **Frontend:** HTML5, CSS3

## 📂 Project Structure
- `app.py`: The Flask server that handles web requests and runs the model.
- `Housing price.ipynb`: The Jupyter Notebook containing data cleaning, feature engineering, and model training.
- `global_house_model.pickle`: The serialized Machine Learning model.
- `bengaluru_house_prices_model.pickle`: The specific model used for Bengaluru data.
- `templates/`: HTML files for the web interface.
- `global_house_purchase_dataset.csv`: The raw dataset used for training.

## ⚙️ How to Run Locally

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/Ammaratahir252/Afynix-Digital-House-Price-Prediction.git](https://github.com/Ammaratahir252/Afynix-Digital-House-Price-Prediction.git)
   cd Afynix-Digital-House-Price-Prediction

   pip install flask pandas scikit-learn numpy
   python app.py

Key Features

Exploratory Data Analysis (EDA): Handled missing values and outliers in Jupyter.

Model Integration: Integrated a .pickle model into a live Flask environment.

Dynamic UI: A simple and intuitive interface for user input.