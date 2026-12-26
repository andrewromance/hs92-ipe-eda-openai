"""
src/cleaning.py

Cleaned dataframes; removing data with missing values and/or unidentifiable country/product codes
"""

import pandas as pd

DATASET_URL = 'https://github.com/andrewromance/hs92-ipe-eda-openai/releases/download/v2026.04.22/hs92_country_product_year_4.csv'
PARTNERS_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/main/data/hs92_country_country_year.csv.zip'
PRODUCTS_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/refs/heads/main/data/hs92_atlas.csv'
LOCATIONS_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/refs/heads/main/data/hs92_locations_unofficial.csv'

df = pd.read_csv(DATASET_URL, low_memory=False)
partners = pd.read_csv(PARTNERS_URL, compression='zip', low_memory=False)
products = pd.read_csv(PRODUCTS_URL, low_memory=False)
locations = pd.read_csv(LOCATIONS_URL, low_memory=False)

