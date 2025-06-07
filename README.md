# Pandemic Traffic Footprint

## Weather, Mobility and Air Quality in Berlin Before, During and After COVID-19

**Version:** 0.1.0  
This project explores how the COVID-19 pandemic affected traffic volume and air quality in Berlin, using open urban data sources from 2018, 2021, and 2024.

---

## 1. Overview

**Purpose:**  
To analyze the influence of COVID-19 lockdowns and recovery on urban traffic patterns and pollutant levels in Berlin.

**Research Context:**  
The project is conducted as part of the Research Software Engineering (RSE) course. It aims to apply sustainable, reproducible data workflows to answer socially relevant questions.

**Key Goals:**

- Compare traffic density and speeds pre-, during-, and post-pandemic
- Correlate traffic with measured pollutant levels (PM, NOx, O₃, etc.)
- Investigate how weather modulates pollution/traffic relationships

**Date of Creation:**  
June 2025

---

## 2. Table of Contents

1. Overview
2. Table of Contents
3. Project Structure
4. Installation
5. Usage
6. Data
7. Reproducibility
8. Contribution
9. License
10. Citation
11. Contact
12. Acknowledgments

---

## 3. Project Structure

```bash
data/
├── raw/
│   ├── weather/         # Berlin climate data
│   ├── traffic/         # Berlin traffic data
│   └── air_quality/     # Berlin air quality data
├── metadata/            # XLSX with sensor/station metadata
├── processed/           # Cleaned and aligned datasets

src/
├── bin/                 # Entry-point scripts

notebooks/               # Jupyter notebooks
results/                 # Figures, plots etc.
tests/                   # Unit tests
docs/                    # Project documentation
```

---

## 4. Installation

### Prerequisites

- Python ≥ 3.10
- Recommended: conda or virtualenv

### Required Libraries

See `requirements.txt` for exact versions.

- pandas
- matplotlib / seaborn
- numpy
- jupyter

### Instructions

```bash
git clone https://gitup.uni-potsdam.de/sokolovski/pandemic-traffic-footprint.git
cd pandemic-traffic-footprint
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 5. Usage

### Example Notebooks

- `01-eda.ipynb`...

### Example CLI Command

```bash
echo "Hello World!"
```

---

## 6. Data

- All raw data is located in `data/raw/` and described in per-folder `description.md` files
- Metadata is stored in `data/metadata/` as `.xlsx` files
- Processed outputs are saved in `data/processed/`

---

## 7. Reproducibility

- All code is modular and tracked via Git
- Processing scripts use fixed seeds where applicable
- For full reproducibility:
  - Use `requirements.txt`
  - Run scripts in order via Snakemake pipeline

---

## 8. Contribution

We welcome contributions from students and collaborators.

- Please read our [Code of Conduct](CONDUCT.md)
- See [CONTRIBUTING.md](CONTRIBUTING.md)
- Follow [Conventional Commits](https://www.conventionalcommits.org/)
- Refer to open issues for available tasks

---

## 9. License

**License:** CC-BY-4.0 for data, MIT for code components  
Full license info: [LICENSE](LICENSE)

---

## 10. Citation

> Ilia Sokolovskiy, Elisa Haxhillazi, Federico Bonato.  
> _Pandemic Traffic Footprint: Weather, Mobility and Air Quality in Berlin Before, During and After COVID-19._  
> RSE Course Project, University of Potsdam, 2025.

---

## 11. Contact

**Ilia Sokolovskiy**  
MSc Data Science student  
University of Potsdam  
ilia.sokolovskiy@uni-potsdam.de

**Elisa Haxhillazi**  
MSc Data Science student  
University of Potsdam  
elisa.haxhillazi@uni-potsdam.de

**Federico Bonato**  
MSc Data Science student  
University of Potsdam  
federico.bonato@uni-potsdam.de

---

## 12. Acknowledgments

- RSE Course Team: Prof. Dr. Anna-Lena Lamprecht, MSc. Akshay Devkate, MSc. Sebastian Müller
- Data sources: DWD, Verkehrs­informations­zentrale (VIZ) Berlin, Berliner Luftgütemessnetz
- Team contributors: Federico Bonato, Elisa Haxhillazi, Ilia Sokolovskiy
