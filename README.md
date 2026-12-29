# hs92-ipe-eda-openai
## Examining Global Trade: Exploratory Data Analysis and LLM-Integrated International Political Economy Hypothesis Generation (HS92, 1995-2024)

### 1. Introduction

**Project Description:**

This project examines patterns in global trade from 1995 to 2024 using HS92 unilateral and bilateral trade data to answer five analytical questions in international political economy (IPE). In addition to analyzing and visualizing data, this project conducts an investigation on the reliability of large language models (LLMs) for hypothesis generation using the OpenAI API.

**Dataset:**
- International Trade Data (HS92, 1995-2024)
    - Harvard Dataverse: https://doi.org/10.7910/DVN/T4CHWJ
    - Country Trade by Product (Unilateral Trade, 4-digit)
    - Country Trade by Partner (Bilateral Trade)

**Topics explored:**
- Technology-critical exports in African emerging market economies following the advent of consumer-grade LLMs.
- China's shifting export dependence on Western and non-Western economies.
- The European Union's potential reliance on Russian non-energy resources.
- Changes in U.S. import reliance across product categories.
- Trade rerouting and supply-chain localization following tariffs and sanctions.
- LLM reliability in hypothesis generation and data interpretation.

### 2. Repository Structure

- `notebook.ipynb`: Exploratory data analysis, data visualizations, and LLM integration.
- `src/cleaning.py`: Data loading and cleaning.
- `src/utils.py`: Helper functions and variables.
- `data/`: Supporting datasets and lookup tables.
- `LICENSE.md`: Project license.

### 3. Getting Started

**Clone the repository:**

```bash
git clone https://github.com/andrewromance/hs92-ipe-eda-openai.git
cd hs92-ipe-eda-openai
```

**Install the required libraries:**

```bash
pip install pandas numpy matplotlib seaborn openai python-dotenv notebook
```

**OpenAI API configuration:**

To reproduce the LLM integration, create a `.env` file in the repository's root directory containing your OpenAI API key:

```env
OPENAI_API_KEY=your_api_key_here
```

An API key is not required to view the saved model outputs. Do not commit your `.env` file or API key to GitHub.

**Launch Jupyter Notebook:**

```bash
jupyter notebook
```

Open `notebook.ipynb` to explore the project. The required datasets are automatically loaded and cleaned through `src/cleaning.py`.

### 4. License

This project's original material is licensed under the Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0) license. See [LICENSE.md](LICENSE.md) for details.

The underlying datasets are attributed to the Growth Lab at Harvard University and remain subject to their respective terms.