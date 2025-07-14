# Air Quality Subworkflow Documentation

## Overview

This document describes the air quality data processing subworkflow implemented as part of the pandemic traffic footprint project. The workflow is designed to be modular, reproducible, and well-tested.

## Architecture

### Related Files

1. **`workflow/rules/air_quality.smk`** - Main Snakemake workflow file
2. **`workflow/config/config_air_quality.yaml`** - Configuration file with all parameters

### Workflow Structure

```
Air Quality Workflow
├── run_tests                   # Execute pytest on air quality tests
├── preprocess_air_quality      # Clean and process raw data
├── analyze_air_quality         # Perform statistical analysis
├── visualize_air_quality       # Generate plots and visualizations
└── quality_check              # Validate data quality metrics
```

## Features

### 1. Automated Testing

- Runs pytest on all test files in `tests/air_quality/` before processing
- Ensures code quality and prevents regression
- Logs test results for debugging

### 2. Modular Processing

- **Preprocessing**: Combines raw files, cleans data, handles missing values
- **Analysis**: Statistical summaries, quality assessments, correlation analysis
- **Visualization**: Box plots, seasonal patterns, hourly trends, correlation matrices

### 3. Configuration Management

- YAML-based configuration for all parameters
- Relative paths constructed from workflow directory
- Easy customization without code changes

### 4. Resource Management

- Configurable memory and thread allocation
- Automatic memory scaling with retry attempts
- Runtime limits to prevent hanging jobs

### 5. Comprehensive Logging

- All steps logged to `workflow/logs/`
- Separate log files for each processing step
- Error tracking and debugging support

## Usage

### Basic Execution

```bash
# Navigate to workflow directory
cd workflow

# Run complete workflow
snakemake --snakefile rules/air_quality.smk \
          --configfile config/config_air_quality.yaml \
          --cores 4 \
          --use-conda

# Run specific steps
snakemake --snakefile rules/air_quality.smk run_tests
snakemake --snakefile rules/air_quality.smk preprocess_air_quality
snakemake --snakefile rules/air_quality.smk analyze_air_quality
snakemake --snakefile rules/air_quality.smk visualize_air_quality
```

### Workflow Validation

```bash
# Check syntax
snakemake --snakefile rules/air_quality.smk --lint

# Dry run
snakemake --snakefile rules/air_quality.smk --dry-run

# View dependency graph
snakemake --snakefile rules/air_quality.smk --dag | dot -Tpng > workflow_dag.png
```

## Configuration

### Key Parameters

| Parameter            | Description                    | Default                               |
| -------------------- | ------------------------------ | ------------------------------------- |
| `conda_env`          | Path to conda environment file | `../../environment.yml`               |
| `raw_data_dir`       | Input data directory           | `../../data/raw/air_quality`          |
| `processed_data_dir` | Processed data output          | `../../data/processed/air_quality`    |
| `results_dir`        | Analysis results directory     | `../../results/air_quality_eda`       |
| `plots_dir`          | Visualization output           | `../../results/air_quality_eda/plots` |
| `threads`            | Number of processing threads   | `4`                                   |
| `memory_limit`       | Memory limit for processing    | `8GB`                                 |

### Quality Thresholds

- **Data Completeness**: Minimum 80% complete data required
- **Outlier Percentage**: Maximum 5% outliers allowed
- **File Validation**: Automatic checks for required input files

## Output Files

### Processed Data

- `processed_air_quality_data.csv` - Cleaned and standardized dataset

### Analysis Results

- `summary_statistics.csv` - Descriptive statistics for all variables
- `analysis_summary_report.md` - Comprehensive analysis report
- `correlation_matrix.csv` - Correlation coefficients between pollutants

### Visualizations

- `pollutant_comparison_boxplots.png` - Comparative analysis plots
- `seasonal_patterns.png` - Seasonal trend analysis
- `hourly_patterns.png` - Diurnal variation patterns
- `pollutant_correlations.png` - Correlation heatmaps

### Log Files

- `air_quality_tests.log` - Test execution results
- `preprocess_air_quality.log` - Preprocessing step logs
- `analyze_air_quality.log` - Analysis step logs
- `visualize_air_quality.log` - Visualization step logs
- `data_quality_check.log` - Quality validation results

## Integration with Master Workflow

This subworkflow is designed to integrate with the master Snakefile:

```python
# In main Snakefile
include: "rules/air_quality.smk"
include: "rules/traffic.smk"
include: "rules/weather.smk"

rule all:
    input:
        # Air quality outputs
        rules.all_air_quality.output,
        # Traffic outputs
        rules.all_traffic.output,
        # Weather outputs
        rules.all_weather.output
```

## Dependencies

### Python Packages

- pandas >= 1.5.0
- numpy >= 1.21.0
- matplotlib >= 3.5.0
- seaborn >= 0.11.0
- pytest (for testing)

### System Requirements

- Conda or Mamba for environment management
- Snakemake >= 7.0
- Minimum 8GB RAM recommended
- 4+ CPU cores for optimal performance

## Troubleshooting

### Common Issues

1. **Memory Errors**: Increase `memory_limit` in config file
2. **Test Failures**: Check test logs in `workflow/logs/air_quality_tests.log`
3. **Missing Files**: Verify input data exists in `data/raw/air_quality/`
4. **Environment Issues**: Ensure conda environment is activated

### Debug Mode

```bash
# Run with verbose output
snakemake --snakefile rules/air_quality.smk --verbose

# Check specific rule logs
cat workflow/logs/preprocess_air_quality.log
```
