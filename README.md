# Shopper Spectrum

An e-commerce analytics project for grouping customers by purchase behavior and exploring product recommendations.

## What’s inside

- [Analysis notebook](Shopper_Spectrum_Customer_Segmentation_%26_Product_Recommendations_in_E_Commerce.ipynb) for recency, frequency, and monetary value (RFM) analysis and clustering.
- [Streamlit app](app.py) with a segmentation form and a product-code recommendation view.
- [Clustered customer data](rfm_clustered.csv) and the fitted scaler and K-means artifacts.

The app expects `product_similarity.csv` in the repository root. That file is required at startup and is missing from the checked-in files. Start with the notebook to review the analysis.
