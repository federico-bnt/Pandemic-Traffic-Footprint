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

> **TODO:** Fill out the table.

| Abstract Workflow Node (Operation) | Input(s) | Output(s) | Implementation |
| ---------------------------------- | -------- | --------- | -------------- |
| ...                                | ...      | ...       | ...            |
