# Pandemic Traffic Footprint

## Weather, Mobility and Air Quality in Berlin Before, During and After COVID-19

**Version:** 0.2.0  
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

**Date of Project Initialization:**  
June 7th 2025

**Date of Project Completion:**  
July 20th 2025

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

The project follows a standardized layout to ensure clarity, reproducibility, and ease of maintenance. Key directories are organized by their function.

```bash
.
├── .gitlab/             # GitLab CI/CD and merge request templates
├── archive/             # Stores outputs from initial exploratory analysis and data pre-processing
├── data/                # Project data, separated into raw, processed (Dynamic Snakemake Outputs), and metadata
├── docs/                # Project documentation, requirements, and diagrams
├── literature/          # Reviewed papers and relevant literature
├── notebooks/           # Jupyter notebooks for exploratory data analysis (EDA)
├── results/             # Dynamic Snakemake Outputs of the reproducible pipeline (plots, reports)
├── src/                 # Modular Python source code for the pipeline
├── tests/               # Unit and integration tests for the source code
├── workflow/            # Snakemake workflow definition and configuration
├── .gitignore           # Specifies files and directories to be ignored by Git
├── CONDUCT.md           # Code of Conduct for contributors
├── CONTRIBUTING.md      # Guidelines for contributing to the project
├── environment.yml      # Conda environment definition for reproducibility
├── LICENSE              # Project software license
└── README.md            # This file: project overview
```

---

## 4. Installation

### Prerequisites

- **Python ≥ 3.11** (managed via conda)
- **Conda or Mamba** for environment management
- **Git** for version control

### Environment Setup

The project uses conda for dependency management via `environment.yml`:

```bash
# Clone the repository
git clone https://gitup.uni-potsdam.de/sokolovski/pandemic-traffic-footprint.git
cd pandemic-traffic-footprint

# Create and activate conda environment
conda env create -f environment.yml
conda activate ptf_env

# Verify installation
python --version  # Should show Python 3.11.x
snakemake --version  # Should show Snakemake version
```

### Dependencies Included

The conda environment includes:

- **Core Libraries**: pandas, numpy, matplotlib, seaborn
- **Workflow Management**: snakemake
- **Jupyter Support**: ipykernel
- **Python 3.11** with optimized performance

---

## 5. Usage

### Snakemake Workflows

The project includes modular Snakemake workflows for reproducible data processing:

#### Air Quality Subworkflow

Process air quality data through preprocessing, analysis, and visualization:

```bash
# Ensure conda environment is activated
conda activate ptf_env

# Run complete air quality workflow
cd workflow
snakemake --snakefile rules/air_quality.smk \
          --configfile config/config_air_quality.yaml \
          --cores 4 \
          --use-conda

# Run specific steps
snakemake --snakefile rules/air_quality.smk run_tests                 # Run tests only
snakemake --snakefile rules/air_quality.smk preprocess_air_quality    # Preprocessing only
snakemake --snakefile rules/air_quality.smk analyze_air_quality       # Analysis only
snakemake --snakefile rules/air_quality.smk visualize_air_quality     # Visualizations only
```

#### Workflow Features

- **Automated Testing**: Runs pytest before processing to ensure code quality
- **Modular Design**: Separate rules for preprocessing, analysis, and visualization
- **Conda Integration**: Uses `environment.yml` for dependency management
- **Comprehensive Logging**: All steps logged to `workflow/logs/`
- **Quality Checks**: Built-in data quality validation
- **Resource Management**: Configurable memory and thread allocation

### Pre-Processing & EDA Notebooks

- `air_EDA.ipynb` - Air quality exploratory data analysis
- `Traffic Dataset Analysis.ipynb` - Traffic data exploration
- `weather_data_analysis.ipynb` - Weather data analysis

---

## 6. Data

- All raw data is located in `data/raw/` and described in per-folder `description.md` files
- Metadata is stored in `data/metadata/` as `.xlsx` files
- Processed outputs are saved in `data/processed/`

---

## 7. Reproducibility

- All code is modular and tracked via Git
- Processing scripts use fixed seeds where applicable
- **Snakemake Workflows**: Reproducible data processing pipelines with dependency tracking
- **Conda Environments**: Consistent dependency management via `environment.yml`
- **Automated Testing**: pytest integration ensures code quality before processing
- **Configuration Management**: YAML-based configuration for all workflows
- For full reproducibility:
  - Use `environment.yml` for conda environment setup
  - Run workflows via Snakemake pipeline: `snakemake --use-conda --cores 4`
  - Execute test scripts to validate workflow functionality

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

```

```
