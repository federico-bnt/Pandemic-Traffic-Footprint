# Weather Data Workflow

This document describes the weather data processing workflow for the Pandemic Traffic Footprint project.

## Overview

The weather workflow processes meteorological data from Berlin weather stations, providing environmental context for traffic and air quality analysis. Weather conditions significantly influence both traffic patterns and pollutant dispersion.

## Quick Start

```bash
# Activate environment
conda activate ptf_env

# Run complete weather workflow from project root
snakemake -s workflow/rules/weather.smk --directory workflow --use-conda -c 4

# Or individual steps
snakemake -s workflow/rules/weather.smk run_tests --directory workflow --use-conda -c 4
snakemake -s workflow/rules/weather.smk preprocess_weather --directory workflow --use-conda -c 4
snakemake -s workflow/rules/weather.smk analyze_weather --directory workflow --use-conda -c 4
snakemake -s workflow/rules/weather.smk visualize_weather --directory workflow --use-conda -c 4
```

## Data Sources

- **German Weather Service (Deutscher Wetterdienst - DWD)**
- **Station**: Berlin-Tempelhof and other Berlin area stations
- **Time Period**: 2018, 2021, 2024
- **Temporal Resolution**: Hourly measurements
- **Data Format**: DWD standard format with MEASUREMENT_DATE (YYYYMMDDHH)

## Weather Variables

The workflow focuses on five key meteorological parameters:

### Core Variables

1. **AIR_TEMPERATURE** (°C) - Affects pollutant chemistry and traffic behavior
2. **RELATIVE_HUMIDITY** (%) - Influences pollutant formation and dispersion
3. **PRECIPITATION_HEIGHT** (mm/h) - Directly impacts traffic patterns and air quality
4. **WIND_SPEED** (m/s) - Primary factor in pollutant dispersion
5. **WIND_DIRECTION** (degrees) - Determines pollutant transport patterns

### Environmental Effects

- **Temperature**: Affects ozone formation, vehicle efficiency, travel demand
- **Humidity**: Influences secondary pollutant formation
- **Precipitation**: Washes out pollutants, reduces traffic volume
- **Wind**: Primary driver of pollutant dispersion and transport

## Workflow Steps

### 1. Data Preprocessing

- **Input**: Raw DWD weather files with MEASUREMENT_DATE format
- **Processing**:
  - DateTime conversion from YYYYMMDDHH format to standard datetime
  - Data validation and quality checks
  - Missing value handling and interpolation
  - Unit conversions and standardization
  - Temporal alignment to hourly resolution
- **Output**: `data/processed/weather/merged_weather_data.csv`

### 2. Statistical Analysis

- **Descriptive Statistics**: Mean, median, variance for each variable
- **Temporal Patterns**: Seasonal cycles, daily patterns
- **Anomaly Detection**: Identification of unusual weather events
- **Data Quality Assessment**: Completeness and outlier analysis
- **Output**: `results/weather_eda/weather_statistics_summary.csv`

### 3. Correlation Analysis

- **Inter-variable Relationships**: Temperature-humidity correlations
- **Seasonal Patterns**: Annual cycles and seasonal statistics
- **Statistical Testing**: T-tests and Cohen's d for period comparisons
- **Output**: `results/weather_eda/air_temperature_humidity_t_and_cohens_summary.csv`

### 4. Visualization

- **Time Series Plots**: Long-term trends and seasonal patterns
- **Distribution Analysis**: Histograms and box plots by period
- **Correlation Matrices**: Weather variable relationships
- **Seasonal Decomposition**: Trend, seasonal, and residual components
- **Output**: `results/weather_eda/plots/annual_air_temperature_humidity_analysis.png`

## Expected Patterns

### Seasonal Cycles

- **Temperature**: Clear annual cycle with summer peaks, winter lows
- **Humidity**: Inverse relationship with temperature, higher in winter
- **Precipitation**: Variable seasonal patterns, potential summer storms
- **Wind**: Seasonal variations in strength and direction patterns

### Daily Cycles

- **Temperature**: Diurnal cycle with afternoon peaks
- **Humidity**: Inverse diurnal pattern to temperature
- **Wind**: Often stronger during day due to thermal effects
- **Precipitation**: May show diurnal patterns depending on season

### Pandemic Period Differences

Weather patterns should remain relatively consistent across years, serving as a natural "control" for the study:

- **2018**: Baseline meteorological conditions
- **2021**: Potential climate variability or extreme events
- **2024**: Continuation of natural climate patterns

## Data Structure

Weather data uses DWD standard format:

```
Original Format:
MEASUREMENT_DATE | AIR_TEMPERATURE | RELATIVE_HUMIDITY | PRECIPITATION_HEIGHT | WIND_SPEED | WIND_DIRECTION
2018010100      | 11.9            | 70               | 0.0                  | 18.4       | 210

Processed Format:
datetime            | weather_AIR_TEMPERATURE | weather_RELATIVE_HUMIDITY | ... | year | month | hour
2018-01-01 00:00:00 | 11.9                   | 70                       | ... | 2018 | 1     | 0
```

## Configuration

Weather workflow settings in `workflow/config/config_weather.yaml`:

```yaml
# Key parameters
temporal_resolution: "hourly"
temperature_range: [-30, 45] # °C valid range
humidity_range: [0, 100] # % valid range
wind_speed_max: 50 # m/s maximum reasonable
precipitation_max: 100 # mm/h maximum reasonable
```

## Output Files

```
data/processed/weather/
└── merged_weather_data.csv           # Clean, processed weather data

results/weather_eda/
├── weather_statistics_summary.csv    # Statistical summaries
├── air_temperature_humidity_t_and_cohens_summary.csv  # Correlation analysis
└── plots/
    ├── annual_air_temperature_humidity_analysis.png
    ├── seasonal_patterns_2018_2024.png
    ├── weather_correlation_matrix.png
    └── precipitation_wind_analysis.png

workflow/logs/
├── tests_passed.txt                  # Test completion indicator
├── weather_preprocessing.log         # Data preprocessing log
├── weather_analysis.log              # Statistical analysis log
└── weather_visualization.log         # Visualization log
```

## Data Quality Considerations

- **Missing Data**: Weather stations may have maintenance periods
- **Sensor Accuracy**: Different measurement precision across variables
- **Spatial Representation**: Single station representing Berlin area
- **Extreme Events**: Storms, heat waves may require special handling

## Integration Notes

For cross-domain analysis:

- Weather data provides environmental context for traffic-air quality relationships
- Temporal alignment crucial for understanding cause-effect relationships
- Missing weather data (10.2%) handled gracefully in correlation analysis
- Focus on variables most relevant to traffic and air quality interactions

## Environmental Impact Mechanisms

### Weather → Traffic

- **Precipitation**: Reduces traffic volume, changes route choices
- **Temperature**: Affects travel demand (extreme cold/heat)
- **Wind/Storms**: May reduce travel, especially cycling/walking
- **Visibility**: Fog affects traffic speed and volume

### Weather → Air Quality

- **Wind Speed**: Primary factor in pollutant dispersion
- **Wind Direction**: Determines pollutant transport patterns
- **Temperature**: Affects chemical reaction rates (especially ozone)
- **Humidity**: Influences secondary pollutant formation
- **Precipitation**: Wet deposition removes pollutants from atmosphere

## Quality Assessment Metrics

1. **Completeness**: 89.8% coverage achieved across study period
2. **Temporal Consistency**: Regular hourly measurements maintained
3. **Physical Validity**: All values within reasonable meteorological ranges
4. **Statistical Coherence**: Expected correlations between variables

## Troubleshooting

Common issues and solutions:

1. **Date Format Issues**: MEASUREMENT_DATE requires specific format handling
2. **Missing Station Data**: Some periods may have gaps in measurements
3. **Extreme Value Detection**: Very high/low values need validation
4. **Timezone Considerations**: Ensure consistent time reference across datasets

## References

- DWD Climate Data Center: [Deutscher Wetterdienst](https://www.dwd.de/EN/climate_environment/cdc/cdc_node.html)
- Meteorological Effects on Air Quality: WHO Guidelines
- Weather-Traffic Relationships: Transportation Research Literature
- Berlin Climate: [Berlin-Brandenburg Climate Atlas](https://www.berlin.de/sen/uvk/umwelt/klima/)
