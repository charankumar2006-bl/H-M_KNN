import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors

@st.cache_resource
def load_recommender():
    products = pd.read_csv("handm.csv", dtype={"productId": "string"})

    columns = [
        "productName", "brandName", "mainCatCode",
        "colorName", "details", "materials"
    ]
    products[columns] = products[columns].fillna("").astype(str)
    features = products[columns].agg(" ".join, axis=1)

    matrix = TfidfVectorizer(
        stop_words="english", max_features=20_000
    ).fit_transform(features)

    model = NearestNeighbors(metric="cosine", algorithm="brute")
    model.fit(matrix)
    return products, matrix, model

products, matrix, model = load_recommender()

st.title("H&M Product Recommendations")
selected = st.selectbox(
    "Choose a product",
    products.index,
    format_func=lambda i: (
        f"{products.loc[i, 'productName']} — "
        f"{products.loc[i, 'mainCatCode']} "
        f"(ID: {products.loc[i, 'productId']})"
    ),
)
count = st.slider("Number of recommendations", 1, 10, 5)

distances, indices = model.kneighbors(
    matrix[selected], n_neighbors=count + 1
)
recommendations = products.iloc[indices[0][1:]][
    ["productId", "productName", "mainCatCode", "price", "url"]
]

st.subheader("Similar products")
st.dataframe(recommendations, hide_index=True)