"""
Weather module for processing meteorological data in Berlin.

This module provides comprehensive functionality for analyzing weather data
from the German Weather Service (DWD - Deutscher Wetterdienst), including:

- Meteorological data preprocessing and quality control
- Weather pattern analysis (temperature, humidity, precipitation, wind)
- Seasonal and temporal trend detection
- Weather anomaly identification and statistical testing
- Environmental context for air quality and traffic correlations
- Command-line interface for automated processing

The module focuses on understanding how weather conditions influence both
air quality and traffic patterns, providing essential environmental context
for cross-domain analysis during the COVID-19 pandemic period.

Key Components:
    - file_preprocessing.py: Raw data file handling and parsing
    - data_preprocessing.py: Data cleaning and standardization
    - data_statistics.py: Statistical summaries and descriptive analysis
    - data_anomaly_detection.py: Outlier detection and quality assessment
    - data_statistical_testing.py: Hypothesis testing and significance analysis
    - analysis_blocks.py: Modular analysis components
    - visualizations.py: Plot generation and meteorological visualization
    - wind_speed_category.py: Wind classification and categorization
    - cli.py: Command-line interface for workflow execution

Data Sources:
    DWD (Deutscher Wetterdienst) - German Weather Service
    Metrics: Temperature, humidity, precipitation, wind speed/direction
    Temporal Coverage: 2018-2024 (hourly measurements)
    Spatial Coverage: Berlin-Tempelhof weather station
"""