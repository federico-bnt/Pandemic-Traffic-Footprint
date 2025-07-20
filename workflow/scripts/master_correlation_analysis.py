#!/usr/bin/env python3
"""
Snakemake script for master dataset correlation analysis.
"""

import sys
import os
import logging
import pandas as pd

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

from integration.master_dataset import create_correlation_analysis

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
    master_dataset_path = snakemake.input.master_dataset
    plot_output = snakemake.output.correlation_plot
    summary_output = snakemake.output.summary_stats

    logging.info("Starting correlation analysis...")
    logging.info(f"Input dataset: {master_dataset_path}")
    logging.info(f"Plot output: {plot_output}")
    logging.info(f"Summary output: {summary_output}")

    # Load master dataset
    master_df = pd.read_csv(master_dataset_path)
    logging.info(f"Loaded dataset with shape: {master_df.shape}")

    # Create correlation analysis
    create_correlation_analysis(
        master_df=master_df,
        plot_output=plot_output,
        summary_output=summary_output
    )

    logging.info("Correlation analysis completed successfully!")

except Exception as e:
    logging.error(f"Error in correlation analysis: {str(e)}")
    raise
