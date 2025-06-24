# Project Requirements

This document outlines the functional and non-functional requirements of our data analysis workflow. It serves as the foundation for the design, implementation and orchestration of workflow components in the following development stages.

## Functional Requirements

This project defines a structured and reproducible workflow for assessing the impact of COVID-19 lockdowns on urban traffic and air quality. The system ingests multiple heterogeneous data sources, performs preprocessing, integrates the datasets, and generates insights through exploratory analysis, statistical testing, and modeling.

The key functional components are:

---

### 1. Data Acquisition

The system collects raw data from various sources:

- Meteorological records
- Traffic flow and speed observations
- Air quality measurements

All data are time-stamped and associated with geographical locations to enable alignment and comparison.

---

### 2. Preprocessing

Each dataset is validated and cleaned to ensure consistency and usability. This includes:

- Verifying file integrity and structure
- Handling missing or erroneous entries
- Standardizing formats and units
- Deriving additional time-related features

---

### 3. Integration

The validated datasets are joined based on time and location to create a unified dataset. Additional contextual information such as lockdown phases and geographic metadata is included to enrich the dataset.

---

### 4. Exploratory Analysis

The unified dataset is explored to identify trends and relationships across traffic, pollution, and weather. This includes:

- Phase-based summaries
- Visual comparisons across time
- Correlation analyses

---

### 5. Statistical Testing and Modeling

The workflow applies statistical methods to validate hypotheses about the effect of lockdowns. Time-series models are fitted to capture temporal dynamics and to isolate the impact of external factors like policy changes or weather conditions.

---

### 6. Output and Reporting

Insights and models are visualized through dashboards and reports. The system supports:

- Reproducible analysis documentation
- Export of cleaned datasets and model artifacts
- Scenario-based visual exploration for decision-makers

---

## UML Diagrams

### Abstract Data Analysis Workflow

![Abstract Data Analysis Workflow](img/UML_Abstract%20Data%20Analysis%20Workflow.png)

### Data Ingestion & Preprocessing

![Data Ingestion & Preprocessing](img/UML_Data_Preprocessing.png)

### Analysis & Reporting Workflow

## ![Analysis & Reporting](img/UML_Data_Analysis_Visualization.png)

## Non-Functional Requirements

### Project: Pandemic Traffic Footprint

**Topic:** Weather, Mobility and Air Quality in Berlin Before, During and After COVID-19
**Course:** Research Software Engineering (RSE), University of Potsdam
**Version:** 0.1.0
**Date:** June 2025

---

### Overview

This document outlines the non-functional requirements (NFRs) for the "Pandemic Traffic Footprint" project. While functional requirements define what the workflow _does_ (e.g., analyze traffic and pollution data), non-functional requirements define how the workflow behaves under various constraints, including usability, performance, reproducibility, and legal considerations. These aspects are essential for ensuring the system is robust, sustainable, and fit for academic research and public use.

---

### 1. Portability

**Requirement:**
The workflow shall be operable across all major operating systems, including **Windows**, **macOS**, and **Linux**.

**Rationale:**
As the project is developed in a university setting with diverse user environments, ensuring cross-platform compatibility is critical. The use of Python and standard open-source packages supports this requirement.

**Implementation:**

- All scripts and notebooks must avoid OS-specific commands (e.g., bash-only syntax).
- Python virtual environments (e.g., `venv`, `conda`) must be supported.
- Any future containerization (e.g., Docker) should support multiplatform builds.

---

### 2. Reproducibility

**Requirement:**
The workflow must yield the same results when executed with the same input and configuration.

**Rationale:**
Reproducibility is a cornerstone of scientific research. This is especially relevant in academic and policy contexts where findings must be verified.

**Implementation:**

- All code shall be version-controlled using Git.
- Processing scripts and notebooks must use fixed random seeds where applicable.
- Dependencies are listed in a `requirements.txt` file.
- A reproducible pipeline (e.g., Snakemake) is encouraged.
- Jupyter notebooks must run top-to-bottom without manual intervention.

---

### 3. Usability

**Requirement:**
The workflow shall be easy to install, configure, and use by students or researchers with minimal technical setup.

**Rationale:**
The target users may include students or collaborators without advanced programming experience.

**Implementation:**

- A clear and complete `README.md` guides installation and execution.
- Folder structures and file names follow consistent and intuitive patterns.
- Notebooks must contain markdown cells explaining the analysis.
- CLI scripts should support basic arguments and usage help messages.

---

### 4. Performance

**Requirement:**
The full workflow shall complete execution within maximum of 10 minutes on standard consumer hardware (at least 8GB RAM, 4-core CPU).

**Rationale:**
The goal is to ensure timely feedback during development and usability on personal laptops, without requiring cloud or HPC resources.

**Implementation:**

- Code and data should be optimized to avoid excessive memory or CPU usage.
- Optional performance enhancements (e.g., parallelization) may be explored but must remain optional.

---

### 5. Maintainability

**Requirement:**
The workflow shall be maintainable, modular, and ready for collaborative development.

**Rationale:**
As a university project with multiple contributors and potential future use, the codebase must be easy to extend and maintain.

**Implementation:**

- Code shall follow standard conventions (e.g., PEP8 for Python).
- Versioning through Git with meaningful commit messages.
- Use of Conventional Commits and modular script design.
- Contributions must follow documented guidelines (`CONTRIBUTING.md`).

---

### 6. Legal and Licensing

**Requirement:**
All datasets and software must comply with appropriate open licenses.

**Rationale:**
The project is distributed for educational and research purposes. Legal compliance ensures transparency and reusability.

**Implementation:**

- All third-party tools and libraries must be open source (e.g., MIT, GPL, Apache).
- Raw data from public institutions (e.g., DWD, VIZ Berlin) must be under open or academic-use licenses.
- The overall project uses MIT for code and CC-BY-4.0 for datasets (as per `README.md`).

---

### 7. Ethics and Collaboration

**Requirement:**
All team members and contributors must follow an inclusive and respectful collaboration model.

**Rationale:**
Academic projects must foster a safe, inclusive, and professional environment, especially with diverse team participation.

**Implementation:**

- The team adheres to the Contributor Covenant Code of Conduct (`CONDUCT.md`).
- Any misconduct must be reported to designated team members.
- All contributions will be reviewed for quality, inclusivity, and relevance.

---

### Conclusion

Non-functional requirements are vital to the success, sustainability, and integrity of the "Pandemic Traffic Footprint" project. This document will be updated periodically as the project evolves to reflect emerging needs or constraints.

For feedback or suggestions, contact the project maintainers listed in the `README.md`.

---

## Component Implementation Table

| **Operation**                       | **Input(s)**                       | **Output(s)**                             | **Implementation**                                |
| ----------------------------------- | ---------------------------------- | ----------------------------------------- | ------------------------------------------------- |
| Read Weather Data                   | `produkt_*.txt`                    | Raw weather data table                    | Python script using `pandas.read_csv`             |
| Read Traffic Data                   | Berlin Verkehrsdetektion CSV       | Raw traffic data table                    | Python script using `pandas.read_csv`             |
| Read Air Quality Data               | Luftgütemessnetz CSV               | Raw air quality data table                | Python script using `pandas.read_csv`             |
| Log file loads                      | Filenames, file sizes              | Load metadata log                         | Python script with `logging` module               |
| Compute & verify checksum           | Raw files                          | OK/fail flag                              | Python script using `hashlib`                     |
| Validate UTF‑8 encoding             | Raw files                          | OK/fail flag                              | Python script attempting `bytes.decode('utf-8')`  |
| Check schema                        | Parsed tables                      | Schema match flag                         | Python script with `pandas` + schema definition   |
| Flag low‑quality traffic            | Traffic + `qualitaet` field        | Traffic data with quality flag            | Python script filtering with `pandas`             |
| Log validation errors               | Any validation failure flags       | Error log entries                         | Python `logging`                                  |
| Replace missing codes               | Numeric fields with sentinel codes | NULL‑encoded DataFrame                    | Python `df.replace`                               |
| Impute missing weather values       | Weather DataFrame with NULLs       | Interpolated DataFrame                    | Python `df.interpolate(method='linear')`          |
| Drop rows with >50% missing         | Cleaned DataFrame                  | Filtered DataFrame                        | Python `df.dropna(thresh=df.shape[1]*0.5)`        |
| Detect & remove outliers            | Numeric DataFrame columns          | Outlier‑removed DataFrame                 | Python script using `scipy.stats.zscore`          |
| Notify data owner if many outliers  | Outlier statistics                 | Notification (e.g. email/log)             | Python script with `logging` or `smtplib`         |
| Convert units                       | mm, km/h, min fields               | Standardized SI units                     | Python unit conversions via custom functions      |
| Parse date/time & convert UTC       | `tag` + `stunde`                   | ISO8601 UTC timestamps                    | Python `pd.to_datetime` + `tz_convert('UTC')`     |
| Derive temporal features            | Timestamp                          | `weekday`, `hour_bucket`, `month` columns | Python via `dt.weekday`, `dt.hour`, `dt.month`    |
| Map IDs to geocoordinates           | Station & detector IDs             | DataFrame with lat/lon                    | Python script `df.merge` with lookup table        |
| Lookup lockdown phases              | Date column                        | Lockdown phase flag                       | Python script merging static phase table          |
| Aggregate to hourly grid            | Raw time‑series DataFrame          | Hourly aggregated DataFrame               | Python `df.resample('H').agg(...)`                |
| Merge Weather & AirQuality          | Two DataFrames (time & location)   | Joined DataFrame                          | Python `pd.merge`                                 |
| Left join Traffic data              | Master + traffic DataFrames        | Master+traffic merged DataFrame           | Python `pd.merge(..., how='left')`                |
| Assess join completeness            | Joined DataFrame                   | Join rate %                               | Python script computing `len(joined)/len(master)` |
| Log low join rate if <80%           | Join rate metric                   | Warning log                               | Python `logging` with conditional                 |
| Write cleaned dataset to Parquet    | Final merged DataFrame             | `.parquet` file                           | Python `df.to_parquet`                            |
| Retry on write failure              | Write errors                       | Retry attempts/log                        | Python retry logic with `tenacity`                |
| Load cleaned dataset                | `.parquet` file                    | In‑memory DataFrame                       | Python `pd.read_parquet`                          |
| Compute summaries by lockdown phase | DataFrame + phase flags            | Summary DataFrame                         | Python `groupby` + `agg`                          |
| Plot time series                    | Time‑series DataFrame              | PNG/SVG plots                             | Python `matplotlib.pyplot`                        |
| Generate correlation matrix         | Numeric DataFrame                  | Correlation plot                          | Python `df.corr()` + `matplotlib`                 |
| Phase‑specific imputation           | Phase‑segmented DataFrame          | Imputed DataFrame                         | Python `df.groupby('phase').apply(lambda...)`     |
| Paired t‑tests                      | Pre/during DataFrame arrays        | p‑values, effect sizes                    | Python `scipy.stats.ttest_rel`                    |
| ANOVA                               | Pollutant levels across phases     | ANOVA table                               | Python `statsmodels.formula.api.ols` + `anova_lm` |
| Chi‑square test                     | Contingency DataFrame              | χ² statistic, p‑value                     | Python `scipy.stats.chi2_contingency`             |
| Document null findings              | Test results                       | Text report                               | Python script with Jinja2 templating              |
| STL decomposition                   | Traffic time series                | Seasonal/trend/residual DataFrames        | Python `statsmodels.tsa.seasonal_decompose`       |
| Fit SARIMAX models                  | Time series + exog vars            | Fitted model objects                      | Python `statsmodels.tsa.statespace.SARIMAX`       |
| Switch to Prophet on fail           | Error signal                       | Prophet model output                      | Python `prophet` library                          |
| Hotspot detection                   | Geo‑tagged DataFrame               | GIS hotspot DataFrame                     | Python `geopandas` + `scipy` cluster              |
| Mobility shift analysis             | Traffic bins DataFrame             | Redistribution DataFrame/plots            | Python `pandas` + `matplotlib`                    |
| Weather–pollution interaction       | Wind + pollution DataFrame         | Interaction analysis report               | Python `statsmodels`                              |
| Create dashboards                   | Aggregated metrics                 | HTML dashboards                           | Python `plotly` + `dash`                          |
| Annotate plots with policy dates    | Plot objects + policy metadata     | Annotated visuals                         | Python `matplotlib`                               |
| Generate “what‑if” scenarios        | Trained models                     | Scenario DataFrame/plots                  | Python custom simulation code                     |
| Compile Jupyter Book report         | Notebooks, Markdown, plots         | HTML/PDF book                             | CLI: `jupyter-book build` via Python              |
| Export artifacts                    | Models, GIS DataFrame              | Pickle, shapefiles                        | Python `pickle` + `geopandas.to_file`             |
| Integrate stakeholder feedback      | Reviewer comments                  | Updated reports                           | Manual step (not scripted)                        |
