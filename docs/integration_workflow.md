# Integration Workflow Documentation

This document provides comprehensive instructions for running the integrated cross-domain analysis workflow that combines air quality, traffic, and weather data.

## Overview

The integration workflow is the capstone of the Pandemic Traffic Footprint project, combining three independently processed datasets into a unified analysis that reveals cross-domain relationships and pandemic impacts on urban environmental systems.

## Quick Start

From the project root:

```bash
# Activate environment
conda activate ptf_env

# Run complete workflow (all subworkflows + integration)
snakemake --directory workflow --use-conda -c 4

# Run only integration (if subworkflows already completed)
snakemake integration_only --directory workflow --use-conda -c 4

# Complete project reset
snakemake clean_everything --directory workflow --cores 1

# Show help and all available targets
snakemake help --directory workflow --cores 1
```

## Workflow Architecture

The integration workflow orchestrates six main steps:

1. **Air Quality Subworkflow** - Processes atmospheric monitoring data
2. **Traffic Subworkflow** - Analyzes vehicle counting and speed data
3. **Weather Subworkflow** - Processes meteorological measurements
4. **Master Dataset Creation** - Combines all three datasets by datetime
5. **Correlation Analysis** - Generates cross-domain correlation visualizations
6. **Final Integration** - Completes the unified analysis pipeline

## Master Dataset Specification

### Output File

- **Location**: `data/processed/master/integrated_pandemic_dataset.csv`
- **Size**: 26,298 records × 23 variables
- **Temporal Coverage**: 2018-2024 (hourly resolution)
- **Data Completeness**: 89.8% weather coverage, >96% air quality and traffic coverage

### Variable Structure

#### Air Quality Variables (7 variables)

- `air_quality_co` - Carbon monoxide levels
- `air_quality_no` - Nitric oxide levels
- `air_quality_no2` - Nitrogen dioxide levels
- `air_quality_nox` - Total nitrogen oxides
- `air_quality_o3` - Ozone levels
- `air_quality_pm10` - Particulate matter ≤10μm
- `air_quality_pm2` - Particulate matter ≤2.5μm

#### Traffic Variables (6 variables)

- `traffic_q_kfz` - Total vehicle count (hourly)
- `traffic_v_kfz` - Average vehicle speed
- `traffic_q_pkw` - Passenger car count (hourly)
- `traffic_v_pkw` - Average passenger car speed
- `traffic_q_lkw` - Truck count (hourly)
- `traffic_v_lkw` - Average truck speed

#### Weather Variables (5 variables)

- `weather_AIR_TEMPERATURE` - Air temperature (°C)
- `weather_RELATIVE_HUMIDITY` - Relative humidity (%)
- `weather_PRECIPITATION_HEIGHT` - Precipitation (mm/h)
- `weather_WIND_SPEED` - Wind speed (m/s)
- `weather_WIND_DIRECTION` - Wind direction (degrees)

#### Temporal Variables

- `datetime` - Hourly timestamp
- `year`, `month`, `hour` - Temporal components
- `pandemic_period` - Pre-pandemic, During pandemic, Post-pandemic

## Enhanced Correlation Analysis

### Output Files

1. **Visualization**: `results/master_analysis/correlation_matrix_analysis.png` (8.4MB)
2. **Summary Statistics**: `results/master_analysis/master_dataset_summary.csv`

### Analysis Components

#### 1. Complete Cross-Domain Correlation Matrix

- **18×18 correlation matrix** with clean, uncluttered design
- **No text annotations** for improved readability
- **Color-coded relationships**: Red (positive), Blue (negative)
- **Domain abbreviations**: AQ (Air Quality), TR (Traffic), WX (Weather)

#### 2. Top 15 Cross-Domain Correlations

- **Color-coded by domain pairs**:
  - 🟠 Air Quality ↔ Traffic correlations
  - 🟢 Air Quality ↔ Weather correlations
  - 🔵 Traffic ↔ Weather correlations
- **Ranked by absolute correlation strength**
- **Domain-specific legend**

#### 3. Cross-Domain Scatter Plots

Three scatter plots showing strongest relationships across domains:

- **Air Quality vs Traffic** - Strongest correlation: nox vs pkw (r≈0.47)
- **Air Quality vs Weather** - Strongest correlation: o3 vs temperature (r≈0.61)
- **Traffic vs Weather** - Strongest correlation: kfz vs temperature (r≈0.27)
- **Pandemic period highlighting** with different colors for each period

#### 4. Pandemic Period Comparison

- **Bar chart** showing average correlation strength by period
- **Sample sizes** for each period (n≈8,758 each)
- **Statistical significance** of period differences

### Key Findings

#### Strongest Cross-Domain Relationships

1. **O3 vs Temperature (r=0.61)** - Strongest overall cross-domain correlation
2. **NOx vs PKW Traffic (r=0.47)** - Clear traffic-pollution relationship
3. **Temperature effects** - Multiple air quality variables correlated with temperature
4. **Weather impacts** - Wind speed and precipitation affect both traffic and air quality

#### Pandemic Period Effects

- **107 total cross-domain correlations** identified
- **Correlation strength changes** across pandemic periods
- **Different patterns** in pre-, during-, and post-pandemic relationships

## Data Integration Strategy

1. **Temporal Alignment**: All datasets joined on hourly `datetime` (constructed from day/month/year/hour for traffic data)
2. **Spatial Aggregation**: Multiple stations/sensors averaged within each domain
3. **Missing Data**: Left join preserving all air quality records (30% minimum completeness threshold)
4. **Column Naming**: Domain prefixes (`air_quality_`, `traffic_`, `weather_`)
5. **Period Labels**: Consistent pandemic period classification
6. **Pollutant Selection**: Focus on key pollutants to avoid multicollinearity:
   - **PM2.5** (not PM10 due to 0.87 correlation)
   - **NO2** (not NO due to 0.84 correlation)
   - **O3** (distinct pattern)
7. **Data Structure Handling**:
   - Air quality: Pivot from long format (pollutant/value) to wide format
   - Traffic: Create datetime from separate day/month/year/hour components
   - Weather: Handle MESS_DATUM_WS_ID and focus on key meteorological variables

## Expected Results

The correlation analysis will show:

- **Air Quality vs Traffic**: Expected negative correlation (more traffic = higher pollution), particularly PM2.5 and NO2 with vehicle counts
- **Weather vs Air Quality**: Temperature/humidity effects on pollutant dispersion, wind speed impact on air quality
- **Traffic vs Weather**: Weather influence on traffic patterns (rain/snow reducing traffic)
- **Pandemic Effects**:
  - 2018 (Pre-pandemic): Normal traffic-pollution relationships
  - 2021 (During pandemic): Reduced traffic volumes, altered correlation patterns
  - 2024 (Post-pandemic): Recovery patterns, potentially different from pre-pandemic baseline

## Key Improvements Based on Data Structure Analysis

1. **Pollutant Focus**: Reduced from 4 to 3 key pollutants to avoid multicollinearity
2. **Robust Datetime Handling**: Traffic data datetime creation from components with error handling
3. **Long Format Support**: Proper pivoting of air quality pollutant/value structure
4. **Cross-Domain Emphasis**: Visualization focuses on correlations between different domains
5. **Data Quality**: Lower completeness threshold (30%) to accommodate real-world missing data

## Troubleshooting

If integration fails:

1. Check that all subworkflows completed successfully
2. Verify input files exist in `data/processed/` directories
3. Check logs in `workflow/logs/` for detailed error messages
4. Run individual subworkflows first if needed
