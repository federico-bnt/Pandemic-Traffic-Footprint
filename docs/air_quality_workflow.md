# Air Quality Data Workflow

This document describes the air quality data processing workflow for the Pandemic Traffic Footprint project.

## Overview

The air quality workflow processes atmospheric monitoring data from Berlin's air quality monitoring network, focusing on key pollutants relevant to traffic-related emissions.

## Quick Start

```bash
# Activate environment
conda activate ptf_env

# Run complete air quality workflow from project root
snakemake -s workflow/rules/air_quality.smk --directory workflow --use-conda -c 4

# Or individual steps
snakemake -s workflow/rules/air_quality.smk run_tests --directory workflow --use-conda -c 4
snakemake -s workflow/rules/air_quality.smk preprocess_air_quality --directory workflow --use-conda -c 4
snakemake -s workflow/rules/air_quality.smk analyze_air_quality --directory workflow --use-conda -c 4
snakemake -s workflow/rules/air_quality.smk visualize_air_quality --directory workflow --use-conda -c 4
```

## Data Sources

- **Berlin Air Quality Monitoring Network (Berliner Luftgütemessnetz)**
- **Time Period**: 2018, 2021, 2024
- **Temporal Resolution**: Hourly measurements
- **Spatial Coverage**: Multiple monitoring stations across Berlin

## Key Pollutants

The workflow focuses on traffic-related pollutants:

1. **Particulate Matter**:

   - PM2.5 (particles ≤ 2.5 μm) - Primary focus
   - PM10 (particles ≤ 10 μm) - Secondary (high correlation with PM2.5)

2. **Nitrogen Compounds**:

   - NO2 (Nitrogen Dioxide) - Primary traffic indicator
   - NO (Nitric Oxide) - Secondary (high correlation with NO2)
   - NOx (Total Nitrogen Oxides)

3. **Other Pollutants**:
   - O3 (Ozone) - Secondary pollutant, temperature-dependent
   - CO (Carbon Monoxide) - Direct traffic emission

## Workflow Steps

### 1. Data Preprocessing

- **Input**: Raw air quality CSV files
- **Processing**:
  - Data cleaning and validation
  - Temporal alignment (hourly aggregation)
  - Station metadata integration
  - Missing data handling
  - Outlier detection and treatment
- **Output**: `data/processed/air_quality/processed_air_quality_data.csv`

### 2. Exploratory Data Analysis

- **Statistical summaries** by pollutant and time period
- **Temporal pattern analysis** (seasonal, daily cycles)
- **Spatial analysis** across monitoring stations
- **Data quality assessment** (completeness, outliers)
- **Output**: `results/air_quality_eda/analysis_summary_report.md`

### 3. Visualization

- **Pollutant comparison boxplots** across pandemic periods
- **Time series plots** showing temporal trends
- **Correlation heatmaps** between pollutants
- **Spatial distribution maps** (if station coordinates available)
- **Output**: `results/air_quality_eda/plots/`

## Expected Patterns

### Pre-Pandemic (2018)

- Normal seasonal patterns (higher PM in winter, higher O3 in summer)
- Clear weekday/weekend differences
- Traffic-correlated NOx and PM patterns

### During Pandemic (2021)

- Reduced NOx and PM levels due to lockdowns
- Altered temporal patterns (less pronounced rush hour peaks)
- Potentially higher O3 due to reduced NOx titration

### Post-Pandemic (2024)

- Recovery toward pre-pandemic levels
- Possible long-term changes in mobility patterns
- New baselines for pollution levels

## Configuration

Air quality workflow settings are defined in `workflow/config/config_air_quality.yaml`:

```yaml
# Key parameters
temporal_resolution: "hourly"
minimum_completeness: 0.7
outlier_threshold: 3.0
target_pollutants: ["PM2.5", "NO2", "O3", "CO"]
```

## Output Files

```
data/processed/air_quality/
└── processed_air_quality_data.csv    # Clean, processed air quality data

results/air_quality_eda/
├── analysis_summary_report.md        # Statistical summary report
└── plots/
    ├── pollutant_comparison_boxplots.png
    ├── temporal_trends_2018_2024.png
    └── pollutant_correlation_matrix.png

workflow/logs/
├── air_quality_tests.log             # Test execution log
├── preprocess_air_quality.log        # Preprocessing log
├── analyze_air_quality.log           # Analysis log
└── visualize_air_quality.log         # Visualization log
```

## Data Quality Considerations

- **Missing Data**: Handled through interpolation (short gaps) or exclusion (long gaps)
- **Outliers**: Identified using statistical methods and domain knowledge
- **Station Consistency**: Ensure consistent measurement protocols across years
- **Temporal Alignment**: Synchronize with traffic and weather data for integration

## Integration Notes

For cross-domain analysis with traffic and weather data:

- Air quality data serves as the temporal backbone (highest coverage)
- Pollutant selection focuses on traffic-related species
- Temporal aggregation to hourly resolution for consistency
- Missing data patterns considered in correlation analysis

## Troubleshooting

Common issues and solutions:

1. **Memory Issues**: Reduce batch size or increase memory allocation
2. **Missing Files**: Check raw data availability in `data/raw/air_quality/`
3. **Date Parsing Errors**: Verify date format consistency across years
4. **Test Failures**: Run `pytest tests/air_quality/` for detailed error messages

## References

- Berlin Air Quality Monitoring: [Berliner Luftgütemessnetz](https://www.berlin.de/sen/uvk/umwelt/luftqualitaet/luftguetemes/)
- WHO Air Quality Guidelines
- EU Air Quality Directive 2008/50/EC
