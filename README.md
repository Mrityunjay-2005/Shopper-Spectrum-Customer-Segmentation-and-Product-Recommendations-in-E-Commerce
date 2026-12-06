<p align="center">
  <img src="docs/project-banner.svg" width="960" alt="Shopper Spectrum · Customer segmentation and product recommendations">
</p>

# Shopper Spectrum

An e-commerce analytics project for grouping customers by purchase behavior and exploring product recommendations.

## What’s inside

- [Analysis notebook](Shopper_Spectrum_Customer_Segmentation_%26_Product_Recommendations_in_E_Commerce.ipynb) for recency, frequency, and monetary value (RFM) analysis and clustering.
- [Streamlit app](app.py) with a segmentation form and a product-code recommendation view.
- [Clustered customer data](rfm_clustered.csv) and the fitted scaler and K-means artifacts.

The app expects `product_similarity.csv` in the repository root. That file is required at startup and is missing from the checked-in files. Start with the notebook to review the analysis.

## Workflow

1. Use recency, frequency, and monetary value to describe customer purchase behavior.
2. Scale those features and apply K-means to assign a cluster.
3. Explore the Streamlit prediction screen and the item-similarity recommendation interface.
