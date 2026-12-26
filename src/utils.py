"""
utils.py

Helper functions and variables
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import openai as OpenAI

from cleaning import unilateralClean as unilateral
from cleaning import bilateralClean as bilateral

allCountries = set()
for countryId in unilateral['country_id'].unique():
  allCountries.add(countryId)
allCountries = list(allCountries)

africanCountries = [
    'Algeria',
    'Angola',
    'Benin',
    'Botswana',
    'Burkina Faso',
    'Burundi',
    'Cabo Verde',
    'Cameroon',
    'Central African Republic',
    'Chad',
    'Comoros',
    'Congo',
    'Congo, Democratic Republic of the',
    "Côte d'Ivoire",
    'Djibouti',
    'Egypt',
    'Equatorial Guinea',
    'Eritrea',
    'Eswatini',
    'Ethiopia',
    'Gabon',
    'Gambia',
    'Ghana',
    'Guinea',
    'Guinea-Bissau',
    'Kenya',
    'Lesotho',
    'Liberia',
    'Libya',
    'Madagascar',
    'Malawi',
    'Mali',
    'Mauritania',
    'Mauritius',
    'Morocco',
    'Mozambique',
    'Namibia',
    'Niger',
    'Nigeria',
    'Rwanda',
    'Sao Tome and Principe',
    'Senegal',
    'Seychelles',
    'Sierra Leone',
    'Somalia',
    'South Africa',
    'South Sudan',
    'Sudan',
    'Tanzania',
    'Togo',
    'Tunisia',
    'Uganda',
    'Zambia',
    'Zimbabwe'
    ]

europeanUnion = [
    'Austria',
    'Belgium',
    'Bulgaria',
    'Croatia',
    'Cyprus',
    'Czechia',
    'Denmark',
    'Estonia',
    'Finland',
    'France',
    'Germany',
    'Greece',
    'Hungary',
    'Ireland',
    'Italy',
    'Latvia',
    'Lithuania',
    'Luxembourg',
    'Malta',
    'Netherlands',
    'Poland',
    'Portugal',
    'Romania',
    'Slovakia',
    'Slovenia',
    'Spain',
    'Sweden',
    ]

westernCountries = [
    'United States of America',
    'Canada',
    'United Kingdom',
    'Germany',
    'France',
    'Italy',
    'Spain',
    'Netherlands',
    'Belgium',
    'Poland',
    'Sweden',
    'Austria',
    'Ireland',
    'Denmark',
    'Finland',
    'Portugal',
    'Greece',
    'Czechia',
    'Romania',
    'Hungary',
    'Slovakia',
    'Bulgaria',
    'Croatia',
    'Slovenia',
    'Lithuania',
    'Latvia',
    'Estonia',
    'Luxembourg',
    'Cyprus',
    'Malta',
    'Switzerland',
    'Norway',
    'Japan',
    'Korea, Republic of',
    'Australia',
    'New Zealand'
    ]

nonWesternCountries = []
for country in unilateral['country_id'].unique():
  if country not in westernCountries:
    nonWesternCountries.append(country)

allProducts = set()
for productId in unilateral['product_hs92_code'].unique():
  allProducts.add(productId)
allProducts = list(allProducts)

technologyComponents = [
    '8517',
    '8541',
    '8542',
    '8504',
    '8536',
    '8473',
    '8483',
    '8544'
    ]

techCriticalProducts = [
    '8105',
    '2603',
    '7403',
    '2846',
    '2615',
    '8112',
    '7110'
    ]

nonEnergyProducts = []
for product in allProducts:
  if not str(product).startswith('27'):
    nonEnergyProducts.append(product)

def printUnderscoreSeparator():
  print("_" * 135)
  return

def printDottedSeparator():
  print("_ " * 68)
  return

def isCountry(country):
  return (unilateral['country_id'].isin(country))

def isProduct(id):
  return (unilateral['product_hs92_code'].isin(id))

def analyze(country,product,year,sortBy):
    return (
        unilateral[(isCountry(country)) & (isProduct(product)) & (unilateral['year'] == year)]
        .groupby(['year','country_id','product_id','product_hs92_code'],as_index=False)
        [['export_value','import_value','global_market_share','export_rca']]
        .agg({'export_value': 'sum','import_value': 'sum','global_market_share': 'mean','export_rca': 'mean'})
        .sort_values(by=[(sortBy)],ascending=False)
    )

def analyzeRange(country,product,start,end,sortBy):
  temp = []
  for year in range(start,end+1):
    temp.append(analyze((country),(product),(year),(sortBy)))
  return pd.concat(temp)

def analyzePartners(country,partner,year,sortBy):
    return (
        bilateral[(bilateral['country_id'].isin(country))
        & (bilateral['partner_country_id'].isin(partner)
        & (bilateral['year'] == year))]
        .sort_values(by=[(sortBy)],ascending=False)
    )

def analyzePartnersRange(country,partner,start,end,sortBy):
    temp = []
    for year in range(start,end+1):
        temp.append(analyzePartners(country,partner,year,sortBy))
    return pd.concat(temp)

def analyzePartnersYoY(country,partner,start,end,sortBy):
  temp = analyzePartnersRange(country, partner, (start - 1), end, sortBy)
  temp = temp.sort_values(['country_id', 'partner_country_id', 'year'])
  temp['rank_metric'] = temp[sortBy]
  temp[['export_value', 'import_value', 'trade_value']] = ((
      temp.groupby(['country_id', 'partner_country_id'])[['export_value', 'import_value', 'trade_value']].pct_change()* 100)
      .replace([np.inf, -np.inf], np.nan)
      .round(2)
  )
  return (
      temp[temp['year'] >= start]
      .sort_values(['year', 'rank_metric'], ascending=[True, False])
      .drop(columns=['rank_metric'])
      .dropna()
  )