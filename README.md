# 🎬 Netflix Type Prediction App

This project is a Machine Learning web application that predicts whether a Netflix title is a **Movie** or a **TV Show** based on its features.

---

## 🚀 Features

* Predicts **Movie vs TV Show**
* Uses **Random Forest Classifier**
* Handles **imbalanced data using SMOTE**
* Interactive UI built with **Streamlit**
* Shows prediction with **confidence score**

---

## 📊 Dataset

* Dataset: `netflix_titles.csv`
* Contains information like:

  * Duration
  * Genre
  * Cast
  * Date Added

---

## ⚙️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Imbalanced-learn (SMOTE)
* Streamlit

---

## 🧠 Model Details

* Algorithm: Random Forest
* Features used:

  * `duration_num`
  * `main_genre`
  * `num_genres`
  * `num_cast`
  * `avg_cast_per_genre`
* Data preprocessing:

  * Missing value handling
  * Feature engineering
  * Label encoding
* Imbalance handled using **SMOTE**

---

## 📂 Project Structure

```
├── app.py
├── model.pkl
├── scaler.pkl
├── encoder.pkl
├── netflix_titles.csv
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Run the app

```
streamlit run app.py
```

---

## 📈 Output

* Predicts:

  * 🎬 Movie
  * 📺 TV Show
* Displays prediction confidence

---

## 🔑 Key Insight

The model uses patterns like:

* Short duration → TV Show
* Specific genres → TV Show
* Larger cast → TV Show

---

## 🚀 Future Improvements

* Add more features (country, rating)
* Improve UI design
* Deploy online (Streamlit Cloud)
* Use advanced models like XGBoost

---

## 👨‍💻 Author

* Akash

---

## ⭐ Acknowledgement

Dataset sourced from Netflix public dataset.
