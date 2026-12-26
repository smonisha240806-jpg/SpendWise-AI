# SpendWise AI – Where Did My Money Even Go?

**An Agentic AI Spending Intelligence Assistant for Gen-Z**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![SDG 12](https://img.shields.io/badge/SDG%2012-Responsible%20Consumption-BF8B2E)

## Overview

SpendWise AI is a personal spending intelligence prototype designed to help Gen-Z users understand where their money goes. Unlike traditional expense trackers that primarily display totals and charts, SpendWise AI detects spending patterns, prioritizes important findings and recommends practical actions using rule-based agent logic.

## Problem Statement

Frequent digital payments, online shopping, food deliveries and subscriptions can make it difficult to understand spending habits. Small expenses accumulate over time, while conventional dashboards often leave users to interpret the numbers themselves. SpendWise AI aims to bridge this gap by turning transaction data into actionable insights.

## Key Features

- CSV transaction upload, validation and preprocessing.
- Total, category-wise and monthly spending analysis.
- Detection of frequent purchases, subscriptions, large transactions and spending increases.
- Rule-based agent that ranks findings and selects a high-priority insight.
- Actionable spending recommendations.
- Useful / Not Useful feedback stored in local JSON memory.
- **Ask SpendWise:** answers supported spending-related questions using transaction data.
- Interactive Streamlit dashboard with spending charts.

## System Architecture

```mermaid
flowchart TD
    A[User uploads CSV] --> B[Data preprocessing]
    B --> C[Spending analytics]
    C --> D[Rule-based agent prioritization]
    D --> E[Recommendation engine]
    E --> F[Streamlit dashboard]
    C --> F
    F --> G[User feedback]
    G --> H[JSON feedback memory]
    H --> D
    B --> I[Ask SpendWise]
    I --> F
```

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Application and agent logic |
| Pandas | Transaction processing and analytics |
| Streamlit | Interactive web interface |
| CSV | Transaction input |
| JSON | Local feedback memory |

## Project Structure

```text
SpendWise-AI/
├── data/
│   └── transactions.csv
├── src/
│   ├── agent.py
│   ├── analytics.py
│   ├── chat.py
│   ├── memory.py
│   └── recommender.py
├── app.py
├── streamlit_app.py
└── README.md
```

The application uses a local JSON file for feedback memory. Private transaction data and personal feedback records should not be committed to a public repository.

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/smonisha240806-jpg/SpendWise-AI.git
cd SpendWise-AI
```

### 2. Install dependencies

Ensure Python is installed. Create a virtual environment (recommended):

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the main dependencies:

```bash
python -m pip install pandas streamlit
```

### 3. Run the application

```bash
python -m streamlit run streamlit_app.py
```

Open the local URL displayed in the terminal (typically `http://localhost:8501`).

### 4. Explore the dashboard

Upload a compatible CSV file, review the spending charts and prioritized insight, read the recommendation, provide feedback and try a supported spending-related question.

## Sample Results

The prototype was tested using a sample dataset containing 30 transactions.

| Metric | Result |
| --- | ---: |
| Total expenditure | ₹15,441 |
| Highest spending category | Shopping |
| Total shopping expenditure | ₹5,496 |
| Previous month shopping expenditure | ₹2,198 |
| Current month shopping expenditure | ₹3,298 |
| Monthly shopping increase | Approximately 50% |
| Detected findings | 8 |
| Highest priority score | 100/100 |

The agent recommended reviewing and reducing the shopping budget for the following month. The priority score represents rule-based ranking, not model accuracy.

## Sustainable Development Goal (SDG) Alignment

### SDG 12 – Responsible Consumption and Production

SpendWise AI supports the responsible consumption aspect of United Nations Sustainable Development Goal 12 by encouraging mindful spending and informed purchasing decisions among Gen-Z users.

- Helps users recognize repeated and potentially excessive purchases.
- Encourages thoughtful consumption habits.
- Provides practical recommendations for managing spending.
- Improves awareness of personal consumption patterns.

This alignment is indirect: the prototype does not measure environmental impact or sustainable production outcomes.

Learn more: [United Nations – SDG 12](https://sdgs.un.org/goals/goal12).

## Limitations and Future Enhancements

The current version is a rule-based agentic prototype, not a trained machine learning model or a live banking integration. Its insights depend on the uploaded data and predefined rules.

Potential future enhancements include secure banking integration, personalized budgeting, predictive spending analytics and proactive spending alerts.

## References

- [Python documentation](https://docs.python.org/3/)
- [Pandas documentation](https://pandas.pydata.org/docs/)
- [Streamlit documentation](https://docs.streamlit.io/)
- [United Nations Sustainable Development Goals](https://sdgs.un.org/goals)

## Author

**Monisha S**  
Department of Computer Science and Engineering  
Sathyabama Institute of Science and Technology

Developed as part of Professional Training I.

---

*Understand your spending. Make informed decisions. Build responsible habits.*
