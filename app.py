import streamlit as st
import numpy as np
import pickle

model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))
encoder = pickle.load(open('encoder.pkl', 'rb'))

st.title("Netflix Type Prediction")

duration = st.number_input("Duration Number", 1, 500, 90)

genre = st.selectbox("Main Genre", list(encoder.classes_))
genre_encoded = encoder.transform([genre])[0]

num_genres = st.slider("Number of Genres", 1, 10, 2)
num_cast = st.slider("Number of Cast", 1, 20, 3)

avg_cast_per_genre = num_cast / (num_genres + 1)

if st.button("Predict"):
    features = np.array([[duration, genre_encoded, num_genres, num_cast, avg_cast_per_genre]])
    features = scaler.transform(features)

    prediction = model.predict(features)[0]
    prob = model.predict_proba(features)[0]

    if prediction == 1:
        st.success("TV Show")
    else:
        st.success("Movie")