# Kaplan–Meier Survival Dashboard: TCGA Glioblastoma (Brain Tumor)

## 📌 Goal
To visually explore and compare the survival duration of glioblastoma patients using interactive filters for sex and mutation data, helping clinicians and researchers identify survival patterns.

---

## 📁 Dataset
- **Source**: [cBioPortal – TCGA Glioblastoma (GBM) Study](https://www.cbioportal.org/)
- **Format**: TSV (manually downloaded and cleaned)
- **File**: `data_clinical.tsv`

---

## 🧪 Project Files
| File | Description |
|------|-------------|
| `Untitled (4).ipynb` | Final Jupyter Notebook with all visualizations |
| `app.py` | Streamlit app for Kaplan–Meier Dashboard |
| `requirements.txt` | Python packages needed to run the app |
| `data_clinical.tsv` | Cleaned data used for analysis |
| `Figure1_...` to `Figure5_...` | Static visualizations used in documentation/demo |

---

## 📊 Visualizations

- **Figure 1**: Boxplot – Survival Duration by Sex  
- **Figure 2**: Bar Chart – Patient Survival Status Count  
- **Figure 3**: Histogram – Distribution of Survival Duration  
- **Figure 4**: Pie Chart – Sex Distribution of Patients  
- **Figure 5**: Interactive Kaplan–Meier Survival Dashboard (Streamlit Screenshot)  

---

## 🧰 Setup Instructions

```bash
# 1. Clone the repository or unzip the downloaded folder
cd Kaplan_Meier_Survival_Dashboard

# 2. Create virtual environment (optional)
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# 3. Install required libraries
pip install -r requirements.txt

# 4. Run the dashboard
streamlit run app.py
```

---

## 🧠 Interpretation
The dashboard and visualizations help in identifying sex-based or mutation-based patterns in glioblastoma patient survival. This tool supports exploratory analysis and could aid further hypothesis generation.

---

## 📌 Conclusion
Survival analysis using Kaplan–Meier curves provides insights into patient longevity patterns. The dashboard offers a flexible way to visualize survival outcomes filtered by clinical variables like sex and mutation code.
## Portfolio Editions

**Public Portfolio Edition:** This repository contains selected source code, the analysis notebook, and documentation for public review.

**Private Development Edition:** A separate private copy is retained by the author and contains additional original development materials. It is not publicly accessible.
