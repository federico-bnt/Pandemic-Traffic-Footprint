# Project Requirements

This document outlines the functional and non-functional requirements of our data analysis workflow. It serves as the foundation for the design, implementation and orchestration of workflow components in the following development stages.

## Functional Requirements

This project develops a modular, reproducible data analysis workflow to assess the impact of COVID-19 lockdowns on traffic and air quality. It integrates heterogeneous datasets (weather, traffic, air quality), processes and enriches them, and performs statistical and predictive analysis to extract actionable insights.

The functional requirements are grouped into six main components:

---

### 1. Data Acquisition

- Ingest weather data (TXT/CSV) from DWD station 399.
- Ingest traffic data from Berlin Verkehrsdetektion system.
- Ingest air quality measurements from Luftgütemessnetz Berlin.
- Support multiple formats (CSV, TXT) and different structures.

---

### 2. Preprocessing

- **Validation**:
  - Verify file integrity using checksums.
  - Ensure UTF-8 encoding.
  - Validate schema consistency (column names and data types).
- **Cleaning**:
  - Replace sentinel values (e.g., -9999.9) with `NULL`.
  - Impute missing values using linear interpolation.
  - Drop rows with >50% missing data.
  - Detect and remove outliers (>3σ).
- **Transformation**:
  - Normalize units (e.g., mm → m, km/h → m/s).
  - Parse timestamps and convert to UTC.
  - Derive temporal features (e.g., weekday, hour bucket, lockdown phase).

---

### 3. Integration

- Join weather and air quality data on timestamp and location.
- Left join traffic data using time and geocode.
- Assess join completeness and log if the join rate is <80%.
- Enrich dataset with station/detector geolocation and contextual metadata.

---

### 4. Exploratory & Statistical Analysis

- Compute phase-based summaries (pre-, during-, post-lockdown).
- Visualize trends (e.g., NO₂ vs traffic volume).
- Generate correlation matrices across weather, traffic, and pollution data.
- Perform hypothesis testing:
  - Paired t-tests, ANOVA, and Chi-square tests.
  - Phase-based comparison of mobility and pollution levels.

---

### 5. Modeling & Interpretation

- Time-series decomposition (STL) for traffic patterns.
- Train SARIMAX models for pollution and traffic forecasting.
- Use Prophet as a fallback if SARIMAX fails to validate.
- Analyze spatial-temporal trends:
  - Identify traffic congestion and pollution hotspots.
  - Study weather–pollution interactions.

---

### 6. Output & Reporting

- Export final integrated dataset to Parquet format.
- Generate interactive dashboards and “what-if” lockdown scenarios.
- Compile results in a reproducible Jupyter Book report.
- Export model artifacts and GIS-ready data.
- Include feedback loop for stakeholder input and revision.

---

## UML Diagrams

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

> **TODO:** Fill out the table.

| Abstract Workflow Node (Operation) | Input(s) | Output(s) | Implementation |
| ---------------------------------- | -------- | --------- | -------------- |
| ...                                | ...      | ...       | ...            |
