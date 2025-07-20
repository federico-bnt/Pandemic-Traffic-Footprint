"""
Traffic module for processing vehicle mobility data in Berlin.

This module provides comprehensive functionality for analyzing traffic data
from the VIZ Berlin (Verkehrsinformationszentrale) traffic monitoring system,
including:

- Vehicle counting and speed analysis
- Traffic pattern detection across different vehicle types
- Hourly, daily, and seasonal mobility patterns
- Pandemic impact assessment on urban mobility
- Data quality assessment and anomaly detection
- Command-line interface for automated processing

The module focuses on understanding how traffic patterns changed during the
COVID-19 pandemic in Berlin, analyzing both passenger cars and commercial
vehicles to capture the full mobility landscape.

Key Components:
    - traffic.py: Core utility functions providing essential data loading, 
      transformation, and plotting capabilities used across the module:
      * load_yearly_data() - Combines monthly CSV files into yearly datasets
      * plot_attribute_trend() - Creates monthly trend visualizations
      * prepare_hourly_data() - Transforms data for hourly pattern analysis
      * plot_hourly_patterns() - Generates comprehensive hourly pattern plots
    - data_ingestion.py: Raw data loading orchestration (uses traffic.py)
    - preprocessing.py: Data cleaning and standardization
    - analysis.py: Statistical analysis and pattern detection
    - hourly_patterns.py: Temporal pattern analysis (uses traffic.py)
    - quality_assessment.py: Data quality evaluation
    - visualization.py: Plot generation and trend visualization (uses traffic.py)
    - cli_traffic.py: Command-line interface for workflow execution

Data Sources:
    VIZ Berlin (Verkehrsinformationszentrale Berlin)
    Metrics: Vehicle counts and speeds (total, passenger cars, trucks)
    Temporal Coverage: 2018-2024 (hourly measurements)
    Spatial Coverage: Selected traffic sensors across Berlin
"""