"""
src/cleaning.py

Cleaned dataframes; removing data with missing values and/or unidentifiable country/product codes
"""

import pandas as pd

UNILATERAL_URL = 'https://github.com/andrewromance/hs92-ipe-eda-openai/releases/download/v2026.04.22/hs92_country_product_year_4.csv'
BILATERAL_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/main/data/hs92_country_country_year.csv.zip'
PRODUCTS_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/refs/heads/main/data/hs92_atlas.csv'
LOCATIONS_URL = 'https://raw.githubusercontent.com/andrewromance/hs92-ipe-eda-openai/refs/heads/main/data/hs92_locations_unofficial.csv'

unilateral = pd.read_csv(UNILATERAL_URL, low_memory=False)
bilateral = pd.read_csv(BILATERAL_URL, compression='zip', low_memory=False)
products = pd.read_csv(PRODUCTS_URL, low_memory=False)
locations = pd.read_csv(LOCATIONS_URL, low_memory=False)

# Replace product and country IDs with names
unilateral["product_id"] = unilateral["product_id"].map(products.set_index("Unnamed: 0")["name"])
unilateral["country_id"] = unilateral["country_id"].map(locations.set_index("location_id")["name_short_en"])
bilateral["country_id"] = bilateral["country_id"].map(locations.set_index("location_id")["name_short_en"])
bilateral["partner_country_id"] = bilateral["partner_country_id"].map(locations.set_index("location_id")["name_short_en"])

# Removal of missing values
unilateralClean = unilateral.dropna()
bilateralClean = bilateral.dropna()

# Removal of data with unspecified country code
unilateralClean = unilateralClean[~(unilateralClean['country_iso3_code'] == 'ANS')]
bilateralClean = bilateralClean[~(bilateralClean['country_iso3_code'] == 'ANS')]
bilateralClean = bilateralClean[~(bilateralClean['partner_iso3_code'] == 'ANS')]

# Removal of data with unidentifiable product code
unilateralClean = unilateralClean[~(unilateralClean['product_hs92_code'] == '9999')]
unilateralClean = unilateralClean[~(unilateralClean['product_hs92_code'] == 'XXXX')]

# Update select country names
unilateralClean['country_id'] = (
    unilateral['country_id']
    .str.replace(r'(?i).*congo, democratic republic of the.*','Dem. Rep. of the Congo',regex=True)
    .str.replace(r'(?i).*viet nam.*','Vietnam',regex=True)
    .str.replace(r'(?i).*palestine, state of.*','Palestine',regex=True)
    .str.replace(r'(?i).*holy see.*','The Vatican',regex=True)
    .str.replace(r'(?i).*côte.*','Ivory Coast',regex=True)
    .str.replace(r'(?i).*korea, republic of.*','South Korea',regex=True)
    .str.replace(r'(?i).*korea, democratic.*','North Korea',regex=True)
    .str.replace(r'(?i).*lao people.*','Laos',regex=True)
    .str.replace(r'(?i).*syrian arab republic.*','Syria',regex=True)
    .str.replace(r'(?i).*tanzania, united republic of.*','Tanzania',regex=True)
)
bilateralClean['country_id'] = (
    bilateral['country_id']
    .str.replace(r'(?i).*congo, democratic republic of the.*','Dem. Rep. of the Congo',regex=True)
    .str.replace(r'(?i).*viet.*','Vietnam',regex=True)
    .str.replace(r'(?i).*palestine, state of.*','Palestine',regex=True)
    .str.replace(r'(?i).*holy see.*','The Vatican',regex=True)
    .str.replace(r'(?i).*côte.*','Ivory Coast',regex=True)
    .str.replace(r'(?i).*korea, republic of.*','South Korea',regex=True)
    .str.replace(r'(?i).*korea, democratic.*','North Korea',regex=True)
    .str.replace(r'(?i).*lao people.*','Laos',regex=True)
    .str.replace(r'(?i).*syrian arab republic.*','Syria',regex=True)
    .str.replace(r'(?i).*tanzania, united republic of.*','Tanzania',regex=True)
)
bilateralClean['partner_country_id'] = (
    bilateral['partner_country_id']
    .str.replace(r'(?i).*congo, democratic republic of the.*','Dem. Rep. of the Congo',regex=True)
    .str.replace(r'(?i).*viet.*','Vietnam',regex=True)
    .str.replace(r'(?i).*palestine, state of.*','Palestine',regex=True)
    .str.replace(r'(?i).*holy see.*','The Vatican',regex=True)
    .str.replace(r'(?i).*côte.*','Ivory Coast',regex=True)
    .str.replace(r'(?i).*korea, republic of.*','South Korea',regex=True)
    .str.replace(r'(?i).*korea, democratic.*','North Korea',regex=True)
    .str.replace(r'(?i).*lao people.*','Laos',regex=True)
    .str.replace(r'(?i).*syrian arab republic.*','Syria',regex=True)
    .str.replace(r'(?i).*tanzania, united republic of.*','Tanzania',regex=True)
)