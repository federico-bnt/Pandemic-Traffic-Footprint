"""
Air Quality module for processing atmospheric pollution data in Berlin.

This module provides comprehensive functionality for analyzing air quality data
from the Berlin Air Quality Monitoring Network, including:

- Data preprocessing and quality assessment
- Pollutant concentration analysis (PM2.5, PM10, NO2, NOx, O3, CO)
- Temporal pattern analysis across pandemic periods
- Visualization of pollution trends and spatial distributions
- Command-line interface for automated processing

The module focuses on understanding how air quality changed during the
COVID-19 pandemic in Berlin, with particular attention to traffic-related
pollutants and their correlation with mobility patterns.

Key Components:
    - preprocessing.py: Data cleaning and standardization
    - analysis.py: Statistical analysis and pattern detection  
    - visualization.py: Plot generation and trend visualization
    - cli_air.py: Command-line interface for workflow execution

Data Sources:
    Berlin Air Quality Monitoring Network (Berliner Luftgütemessnetz)
    Temporal Coverage: 2018-2024 (hourly measurements)
    Spatial Coverage: Multiple monitoring stations across Berlin
"""