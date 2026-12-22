# H&M Content-Based Product Recommender

A small Streamlit app that recommends similar H&M catalog products using product text such as name, category, color, description, and materials.

## How it works

The app combines selected product fields, converts text to TF-IDF vectors, and finds nearby products using cosine distance. This content-based demo does not use customer purchase history, ratings, or personalized user profiles.

## Dataset

The catalog CSV is not included in this repository. Add a copy named `handm.csv` beside `app.py`. Use a dataset you are permitted to use and follow its source's terms. Expected columns: `productId`, `productName`, `brandName`, `mainCatCode`, `colorName`, `details`, `materials`, `price`, and `url`.

## Run the app

Python 3.10 or later is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

## Evaluation

A local check on 50 sampled products found that 76% of the top-five recommendations matched the source product's category on average. This is a category-consistency sanity check, not an accuracy score or a measure of customer satisfaction. Evaluating user relevance requires labeled preferences or interaction data.

## Project files

`app.py` is the Streamlit demo. `model.ipynb` contains the exploration notebook. `requirements.txt` lists dependencies.
