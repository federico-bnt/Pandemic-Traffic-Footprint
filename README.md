# Pandemic Traffic Footprint

## Weather, Mobility and Air Quality in Berlin Before, During and After COVID-19

**Version:** 1.0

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
June 7th, 2025

**Date of Project Completion:**  
July 20th, 2025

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
├── .gitlab/             # GitLab merge request template
├── archive/             # Stores outputs from initial exploratory analysis and data pre-processing
├── data/                # Project data, separated into raw, processed, and metadata
│   ├── raw/             # Raw input data (included in repository)
│   ├── metadata/        # Data descriptions and sensor locations (included)
│   └── processed/       # Processed datasets (created by workflow)
├── docs/                # Project documentation, requirements, and diagrams
├── literature/          # Reviewed papers and relevant literature
├── notebooks/           # Jupyter notebooks for exploratory data analysis (EDA)
├── results/             # Analysis outputs and visualizations (created by workflow)
├── src/                 # Modular Python source code for the pipeline
│   ├── air_quality/     # Air quality data processing modules
│   ├── traffic/         # Traffic data processing modules
│   ├── weather/         # Weather data processing modules
│   └── integration/     # Cross-domain integration and correlation analysis
├── tests/               # Unit and integration tests for the source code
├── workflow/            # Snakemake workflow definition and configuration
│   ├── Snakefile        # Main workflow orchestration file
│   ├── config/          # Configuration files for workflows
│   ├── rules/           # Individual sub-workflow rules (air_quality.smk, traffic.smk, weather.smk)
│   └── scripts/         # Main workflow execution scripts
├── .gitignore           # Specifies files and directories to be ignored by Git
├── CONDUCT.md           # Code of Conduct for contributors
├── CONTRIBUTING.md      # Guidelines for contributing to the project
├── environment.yml      # Conda environment definition for reproducibility
├── LICENSE              # Project software license
└── README.md            # This file: project overview
```

**Note:** The `data/processed/` and `results/` directories are not present upon initial repository cloning. These directories and their subdirectories are automatically created by the Snakemake workflow during execution. Additionally, they are entirely ignored by version control even after creation, as they are present in the `.gitignore` file. The raw data and metadata are included in the repository.

**Important:** The Jupyter notebooks in `notebooks/` are preserved for documentation and exploratory analysis reference only. They contain outdated file paths and should not be executed. Their produced output plots and summaries can be found under the `archive` directory. Please use the Snakemake workflow for all data processing and analysis.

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

### Quick Start - Complete Integrated Workflow

The main workflow combines all three data domains (air quality, traffic, weather) into a comprehensive analysis:

```bash
# Activate environment
conda activate ptf_env

# Run complete integrated analysis from project root
snakemake --directory workflow -c 4

# Show help and available targets
snakemake help --directory workflow --cores 1
```

### Cleanup Commands

```bash
# Partial cleanup (subworkflow outputs only)
snakemake clean_all --directory workflow --cores 1

# Complete project reset (removes all outputs)
snakemake clean_everything --directory workflow --cores 1
```

### Individual Subworkflows

Each data domain can be processed independently:

```bash
# Air Quality Workflow
snakemake -s workflow/rules/air_quality.smk --directory workflow -c 4

# Traffic Workflow
snakemake -s workflow/rules/traffic.smk --directory workflow -c 4

# Weather Workflow
snakemake -s workflow/rules/weather.smk --directory workflow -c 4
```

### Integration-Only Workflow

If subworkflows had been executed individually, you also have an option to only run the cross-domain integration based on the outputs from the previously executed subworkflows:

```bash
snakemake integration_only --directory workflow -c 4
```

## Detailed Workflow Documentation

For comprehensive workflow instructions, see the dedicated documentation:

- **[Air Quality Workflow](docs/air_quality_workflow.md)** - Atmospheric pollution data processing
- **[Traffic Workflow](docs/traffic_workflow.md)** - Vehicle counting and mobility analysis
- **[Weather Workflow](docs/weather_workflow.md)** - Meteorological data processing
- **[Integration Workflow](docs/integration_workflow.md)** - Cross-domain correlation analysis

### Workflow Features

- **Cross-Domain Integration**: Combines air quality, traffic, and weather data by datetime
- **Master Dataset Creation**: Single unified dataset with all metrics (26,298 records × 23 variables)
- **Enhanced Correlation Analysis**: 18-variable analysis with clean visualizations:
  - Complete cross-domain correlation matrix
  - Top 15 cross-domain correlations with domain highlighting
  - Scatter plots for strongest relationships across domains
  - Pandemic period comparison analysis
- **Automated Testing**: pytest integration ensures code quality
- **Comprehensive Logging**: All steps logged with detailed error reporting
- **Resource Management**: Configurable memory and thread allocation

### Exploratory Analysis Notebooks

**Note:** Once again, these notebooks are for documentation and reference purposes only. They contain outdated file paths and should not be executed. Use the Snakemake workflow instead.

- `notebooks/air_EDA.ipynb` - Air quality exploratory analysis
- `notebooks/Traffic Dataset Analysis.ipynb` - Traffic pattern exploration
- `notebooks/weather_data_analysis.ipynb` - Weather data analysis

---

## 6. Data

### Data Organization

- **Raw Data**: Located in `data/raw/` with domain-specific subdirectories (air_quality/, traffic/, weather/)
- **Metadata**: Stored in `data/metadata/` containing sensor locations and data descriptions (.xlsx files)
- **Processed Data**: Generated in `data/processed/` during workflow execution
- **Results**: Analysis outputs and visualizations saved in `results/`

### Data Sources

- **Air Quality**: Berlin Air Quality Monitoring Network (Berliner Luftgütemessnetz)
- **Traffic**: VIZ Berlin (Verkehrsinformationszentrale Berlin)
- **Weather**: DWD (Deutscher Wetterdienst) - German Weather Service

### Data Coverage

- **Temporal Range**: 2018, 2021, 2024 (hourly resolution)
- **Spatial Coverage**: Berlin metropolitan area
- **Integration**: 26,298 records × 23 variables in master dataset

---

## 7. Reproducibility

### Key Features

- **Version Control**: All code is modular and tracked via Git
- **Snakemake Workflows**: Reproducible data processing pipelines with dependency tracking
- **Conda Environments**: Consistent dependency management via `environment.yml`
- **Automated Testing**: pytest integration with 90 tests ensures code quality
- **Configuration Management**: YAML-based configuration for all workflows

### Reproducibility Checklist

1. **Environment Setup**: Use `conda env create -f environment.yml`
2. **Workflow Execution**: Run via Snakemake pipeline: `snakemake --directory workflow -c 4`
3. **Testing**: Execute `pytest tests` to validate functionality
4. **Clean Execution**: Use `snakemake clean_everything --directory workflow --cores 1` for fresh runs

> All of the commands above are supposed to be **strictly** executed from the project root folder!

### Platform Compatibility

**Supported Systems:**

- **Linux** ✅ (Fully supported)
- **macOS** ✅ (Fully supported)
- **Windows** ❌ (Not supported)

**Important Notes:**

- Our Snakemake workflows and tests currently work only on Linux-based systems and macOS
- Execution on Windows is not supported and may result in unexpected behavior
- **Windows Subsystem for Linux (WSL)**: Running the workflow via WSL might work, but this remains unverified and should be considered an optional workaround at your own risk
- **Recommendation**: To ensure proper functionality, the workflow should be run on Linux/macOS or WSL (at your own risk)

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
