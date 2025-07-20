#!/usr/bin/env python3
"""
Snakemake script to create master integrated dataset.
"""

import sys
import os
import logging

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from integration.master_dataset import create_master_dataset

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(snakemake.log[0]),
        logging.StreamHandler()
    ]
)

try:
    # Get file paths from snakemake
    air_quality_path = snakemake.input.air_quality
    traffic_paths = [
        snakemake.input.traffic_2018,
        snakemake.input.traffic_2021, 
        snakemake.input.traffic_2024
    ]
    weather_path = snakemake.input.weather
    output_path = snakemake.output.master_dataset

    logging.info("Starting master dataset creation...")
    logging.info(f"Air quality: {air_quality_path}")
    logging.info(f"Traffic files: {traffic_paths}")
    logging.info(f"Weather: {weather_path}")
    logging.info(f"Output: {output_path}")

    # Create master dataset
    master_df = create_master_dataset(
        air_quality_path=air_quality_path,
        traffic_paths=traffic_paths,
        weather_path=weather_path,
        output_path=output_path
    )

    logging.info(f"Master dataset creation completed successfully!")
    logging.info(f"Final dataset shape: {master_df.shape}")
    logging.info(f"Columns: {list(master_df.columns)}")

except Exception as e:
    logging.error(f"Error creating master dataset: {str(e)}")
    raise
