# Traffic Data Workflow

This document describes the traffic data processing workflow for the Pandemic Traffic Footprint project.

## Overview

The traffic workflow processes vehicle counting and speed data from Berlin's traffic monitoring network, analyzing changes in mobility patterns across the pandemic timeline.

## Quick Start

```bash
# Activate environment
conda activate ptf_env

# Run complete traffic workflow from project root
snakemake -s workflow/rules/traffic.smk --directory workflow --use-conda -c 4

# Or individual steps
snakemake -s workflow/rules/traffic.smk run_tests --directory workflow --use-conda -c 4
snakemake -s workflow/rules/traffic.smk process_traffic_data --directory workflow --use-conda -c 4
snakemake -s workflow/rules/traffic.smk analyze_traffic_patterns --directory workflow --use-conda -c 4
snakemake -s workflow/rules/traffic.smk create_traffic_visualizations --directory workflow --use-conda -c 4
```

## Data Sources

- **Berlin Traffic Information Center (VIZ Berlin)**
- **Time Period**: 2018, 2021, 2024
- **Temporal Resolution**: Hourly aggregated counts and speeds
- **Spatial Coverage**: Traffic counting stations across Berlin
- **Data Format**: CSV files with detector-level measurements

## Traffic Metrics

The workflow analyzes six key traffic variables:

### Vehicle Counts (Hourly)

1. **q_kfz** - Total vehicle count (all vehicle types)
2. **q_pkw** - Passenger car count
3. **q_lkw** - Truck/heavy vehicle count

### Vehicle Speeds (Average)

4. **v_kfz** - Average speed of all vehicles
5. **v_pkw** - Average speed of passenger cars
6. **v_lkw** - Average speed of trucks/heavy vehicles

## Workflow Steps

### 1. Data Ingestion and Cleaning

- **Input**: Raw traffic CSV files for each year
- **Processing**:
  - Data validation and type conversion
  - Handling of missing values and sensor errors
  - Temporal component extraction (year, month, day, hour)
  - Datetime construction from separate components
  - Detector metadata integration
- **Output**: `data/processed/traffic/traffic_{year}_clean.csv`

### 2. Traffic Pattern Analysis

- **Temporal Analysis**:
  - Hourly patterns (rush hour identification)
  - Daily patterns (weekday vs. weekend)
  - Seasonal variations
  - Holiday effects
- **Statistical Summaries**:
  - Volume distributions by vehicle type
  - Speed statistics and congestion indicators
  - Peak period analysis
- **Output**: `results/traffic_eda/analysis.csv`

### 3. Hourly Pattern Extraction

- **Rush Hour Analysis**: Morning (7-9 AM) and evening (4-7 PM) patterns
- **Off-Peak Patterns**: Nighttime and midday traffic
- **Weekend vs. Weekday**: Different mobility patterns
- **Pandemic Impact**: Changes in commuting patterns
- **Output**: `results/traffic_eda/plots/traffic_hourly_patterns.png`

### 4. Quality Assessment

- **Data Completeness**: Missing data patterns by detector and time
- **Outlier Detection**: Unusual traffic patterns or sensor malfunctions
- **Consistency Checks**: Cross-validation between related metrics
- **Temporal Gaps**: Identification of missing time periods

## Expected Patterns

### Pre-Pandemic (2018)

- **Clear Rush Hours**: Morning (7-9 AM) and evening (4-7 PM) peaks
- **Weekday Patterns**: Strong commuting signals
- **Weekend Patterns**: More distributed traffic, later morning start
- **Seasonal Effects**: Summer vacation dips, holiday patterns

### During Pandemic (2021)

- **Reduced Overall Volume**: Significant decrease in total traffic
- **Flattened Rush Hours**: Less pronounced peak periods
- **Changed Temporal Patterns**: More distributed throughout day
- **Increased Freight**: Potentially higher truck ratios due to delivery changes

### Post-Pandemic (2024)

- **Partial Recovery**: Return toward but potentially not to 2018 levels
- **Hybrid Work Effects**: Modified rush hour patterns
- **New Mobility Patterns**: Possible permanent changes in commuting

## Data Structure

Traffic data uses component-based datetime construction:

```
Original Format:
day | month | year | hour | detector_id | q_kfz | v_kfz | q_pkw | v_pkw | q_lkw | v_lkw

Processed Format:
datetime | year | month | hour | traffic_q_kfz | traffic_v_kfz | traffic_q_pkw | traffic_v_pkw | traffic_q_lkw | traffic_v_lkw
```

## Configuration

Traffic workflow settings in `workflow/config/config_traffic.yaml`:

```yaml
# Key parameters
aggregation_level: "hourly"
minimum_completeness: 0.6
outlier_threshold: 2.5
speed_range: [5, 120] # km/h valid range
volume_threshold: 10000 # max hourly vehicles per detector
```

## Output Files

```
data/processed/traffic/
├── traffic_2018_clean.csv            # Cleaned 2018 traffic data
├── traffic_2021_clean.csv            # Cleaned 2021 traffic data
└── traffic_2024_clean.csv            # Cleaned 2024 traffic data

results/traffic_eda/
├── analysis.csv                      # Statistical summary
└── plots/
    ├── traffic_hourly_patterns.png   # Rush hour analysis
    ├── vehicle_type_comparison.png   # Car vs. truck patterns
    └── pandemic_impact_timeline.png  # Year-over-year comparison

workflow/logs/
├── traffic_tests.log                 # Test execution log
├── data_ingestion.log                # Data loading log
├── traffic_analysis.log              # Analysis log
└── traffic_visualization.log         # Visualization log
```

## Data Quality Considerations

- **Sensor Reliability**: Some detectors may have periods of malfunction
- **Construction Effects**: Road work can temporarily affect measurements
- **Detector Consistency**: Different detector types may have varying accuracy
- **Temporal Coverage**: Some detectors may not operate continuously

## Integration Notes

For cross-domain analysis:

- Traffic data aggregated to hourly resolution for datetime alignment
- Multiple detectors averaged spatially within Berlin
- Focus on total vehicle metrics (q_kfz, v_kfz) for primary analysis
- Vehicle type breakdown (pkw/lkw) for detailed analysis

## Pandemic Period Classification

Traffic data contributes to pandemic period labeling:

- **Pre-pandemic**: 2018 data
- **During pandemic**: 2021 data (lockdown periods)
- **Post-pandemic**: 2024 data (recovery phase)

## Quality Assessment Metrics

1. **Completeness**: Percentage of expected hourly measurements
2. **Consistency**: Logical relationships between count and speed
3. **Outlier Rate**: Percentage of values outside normal ranges
4. **Temporal Coverage**: Distribution of data across time periods

## Troubleshooting

Common issues and solutions:

1. **Large File Sizes**: Use chunked processing for memory management
2. **Date Parsing Issues**: Check day/month/year component consistency
3. **Missing Detectors**: Some detectors may not have full year coverage
4. **Speed-Volume Inconsistencies**: May indicate sensor calibration issues

## References

- VIZ Berlin: [Verkehrsinformationszentrale Berlin](https://viz.berlin.de/)
- Traffic Flow Theory: Highway Capacity Manual
- Pandemic Mobility Studies: Google Mobility Reports, Apple Mobility Trends
