"""
Traffic Data Processing Subworkflow
===================================

This Snakemake workflow processes traffic data through data ingestion,
preprocessing, quality assessment, analysis, and visualization stages 
with comprehensive testing and logging.

Author: Research Software Engineering Team  
Date: 2025-07-19
"""

import os
import sys
from pathlib import Path

# Add src directory to Python path for module imports
workflow_dir = os.path.dirname(os.path.dirname(workflow.snakefile))  # Get workflow directory (parent of rules)
project_root = os.path.abspath(os.path.join(workflow_dir, '..'))
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

# Load configuration
configfile: os.path.join(workflow_dir, "config", "config_traffic.yaml")

# Define wildcard constraints
wildcard_constraints:
    dataset="traffic",
    year="(2018|2021|2024)"

# Convert relative paths to absolute paths
def make_absolute(path):
    if os.path.isabs(path):
        return path
    return os.path.abspath(os.path.join(workflow_dir, path))

# Global variables derived from config - convert to absolute paths
RAW_DATA_DIR = make_absolute(config["raw_data_dir"])
PROCESSED_DATA_DIR = make_absolute(config["processed_data_dir"])
RESULTS_DIR = make_absolute(config["results_dir"])
PLOTS_DIR = make_absolute(config["plots_dir"])
LOGS_DIR = make_absolute(config["logs_dir"])
TEST_DIR = make_absolute(config["test_dir"])
CONDA_ENV = make_absolute(config["conda_env"])

# Ensure output directories exist
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

# Target rule - defines the final outputs of the workflow
rule all_traffic:
    input:
        # Testing outputs
        f"{LOGS_DIR}/traffic_tests.log",
        # Data ingestion outputs
        f"{PROCESSED_DATA_DIR}/{config['traffic_2018_raw']}",
        f"{PROCESSED_DATA_DIR}/{config['traffic_2021_raw']}",
        f"{PROCESSED_DATA_DIR}/{config['traffic_2024_raw']}",
        # Preprocessing outputs
        f"{PROCESSED_DATA_DIR}/{config['traffic_2018_clean']}",
        f"{PROCESSED_DATA_DIR}/{config['traffic_2021_clean']}",
        f"{PROCESSED_DATA_DIR}/{config['traffic_2024_clean']}",
        # Quality assessment outputs
        f"{RESULTS_DIR}/{config['quality_assessment_summary']}",
        f"{RESULTS_DIR}/{config['quality_summary_report']}",
        f"{PLOTS_DIR}/{config['quality_plots']}",
        f"{RESULTS_DIR}/{config['traffic_2018_quality']}",
        f"{RESULTS_DIR}/{config['traffic_2021_quality']}",
        f"{RESULTS_DIR}/{config['traffic_2024_quality']}",
        # Analysis outputs
        f"{RESULTS_DIR}/{config['analysis_summary']}",
        # Hourly patterns outputs
        f"{RESULTS_DIR}/{config['hourly_patterns_data']}",
        f"{PLOTS_DIR}/{config['hourly_patterns_plot']}",
        # Visualization outputs
        f"{PLOTS_DIR}/{config['motor_vehicles_plot']}",
        f"{PLOTS_DIR}/{config['passenger_cars_plot']}",
        f"{PLOTS_DIR}/{config['trucks_plot']}"

# Rule to run tests before any processing
rule run_traffic_tests:
    output:
        log_file=f"{LOGS_DIR}/traffic_tests.log"
    params:
        test_dir=TEST_DIR
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=2048,
        runtime=300  # 5 minutes
    log:
        f"{LOGS_DIR}/run_tests.log"
    shell:
        """
        echo "Running traffic tests..." > {log}
        echo "Test directory: {params.test_dir}" >> {log}
        cd "{params.test_dir}"
        python run_all_tests.py > "{output.log_file}" 2>&1
        echo "Tests completed successfully" >> {log}
        """

# Rule to ingest raw traffic data for all years
rule ingest_traffic_data:
    input:
        test_log=f"{LOGS_DIR}/traffic_tests.log"
    output:
        traffic_2018=f"{PROCESSED_DATA_DIR}/{config['traffic_2018_raw']}",
        traffic_2021=f"{PROCESSED_DATA_DIR}/{config['traffic_2021_raw']}",
        traffic_2024=f"{PROCESSED_DATA_DIR}/{config['traffic_2024_raw']}"
    params:
        raw_data_dir=RAW_DATA_DIR,
        processed_data_dir=PROCESSED_DATA_DIR,
        years=config["analysis_years"],
        base_dir=project_root
    conda:
        CONDA_ENV
    threads: config["threads"]
    resources:
        mem_mb=4096,
        runtime=1800  # 30 minutes
    log:
        f"{LOGS_DIR}/ingest_traffic_data.log"
    shell:
        """
        echo "Ingesting traffic data for years: {params.years}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" ingest --years {params.years} >> {log} 2>&1
        echo "Data ingestion completed successfully" >> {log}
        """

# Rule to preprocess traffic data for each year individually
rule preprocess_traffic_data:
    input:
        ingested_data=f"{PROCESSED_DATA_DIR}/traffic_{{year}}.csv"
    output:
        cleaned_data=f"{PROCESSED_DATA_DIR}/traffic_{{year}}_clean.csv"
    params:
        base_dir=project_root
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=2048,
        runtime=600  # 10 minutes
    log:
        f"{LOGS_DIR}/preprocess_traffic_{{year}}.log"
    shell:
        """
        echo "Preprocessing traffic data for year {wildcards.year}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" preprocess --year {wildcards.year} >> {log} 2>&1
        echo "Preprocessing completed for year {wildcards.year}" >> {log}
        """

# Rule to assess quality of all cleaned traffic data
rule assess_traffic_quality:
    input:
        clean_2018=f"{PROCESSED_DATA_DIR}/{config['traffic_2018_clean']}",
        clean_2021=f"{PROCESSED_DATA_DIR}/{config['traffic_2021_clean']}",
        clean_2024=f"{PROCESSED_DATA_DIR}/{config['traffic_2024_clean']}"
    output:
        quality_summary=f"{RESULTS_DIR}/{config['quality_assessment_summary']}",
        quality_report=f"{RESULTS_DIR}/{config['quality_summary_report']}",
        quality_plots=f"{PLOTS_DIR}/{config['quality_plots']}",
        quality_2018=f"{RESULTS_DIR}/{config['traffic_2018_quality']}",
        quality_2021=f"{RESULTS_DIR}/{config['traffic_2021_quality']}",
        quality_2024=f"{RESULTS_DIR}/{config['traffic_2024_quality']}"
    params:
        base_dir=project_root,
        years=config["analysis_years"]
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=3072,
        runtime=900  # 15 minutes
    log:
        f"{LOGS_DIR}/assess_traffic_quality.log"
    shell:
        """
        echo "Assessing traffic data quality for years: {params.years}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" quality --years {params.years} >> {log} 2>&1
        echo "Quality assessment completed successfully" >> {log}
        """

# Rule to analyze traffic data across all years
rule analyze_traffic_data:
    input:
        clean_2018=f"{PROCESSED_DATA_DIR}/{config['traffic_2018_clean']}",
        clean_2021=f"{PROCESSED_DATA_DIR}/{config['traffic_2021_clean']}",
        clean_2024=f"{PROCESSED_DATA_DIR}/{config['traffic_2024_clean']}"
    output:
        analysis_summary=f"{RESULTS_DIR}/{config['analysis_summary']}"
    params:
        base_dir=project_root,
        years=config["analysis_years"]
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=2048,
        runtime=300  # 5 minutes
    log:
        f"{LOGS_DIR}/analyze_traffic_data.log"
    shell:
        """
        echo "Analyzing traffic data for years: {params.years}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" analyze --years {params.years} >> {log} 2>&1
        echo "Traffic analysis completed successfully" >> {log}
        """

# Rule to analyze hourly traffic patterns
rule analyze_hourly_patterns:
    input:
        clean_2018=f"{PROCESSED_DATA_DIR}/{config['traffic_2018_clean']}",
        clean_2021=f"{PROCESSED_DATA_DIR}/{config['traffic_2021_clean']}",
        clean_2024=f"{PROCESSED_DATA_DIR}/{config['traffic_2024_clean']}"
    output:
        hourly_data=f"{RESULTS_DIR}/{config['hourly_patterns_data']}",
        hourly_plots=f"{PLOTS_DIR}/{config['hourly_patterns_plot']}"
    params:
        base_dir=project_root,
        years=config["analysis_years"]
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=3072,
        runtime=600  # 10 minutes
    log:
        f"{LOGS_DIR}/analyze_hourly_patterns.log"
    shell:
        """
        echo "Analyzing hourly traffic patterns for years: {params.years}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" hourly --years {params.years} >> {log} 2>&1
        echo "Hourly patterns analysis completed successfully" >> {log}
        """

# Rule to create traffic visualizations
rule visualize_traffic_data:
    input:
        clean_2018=f"{PROCESSED_DATA_DIR}/{config['traffic_2018_clean']}",
        clean_2021=f"{PROCESSED_DATA_DIR}/{config['traffic_2021_clean']}",
        clean_2024=f"{PROCESSED_DATA_DIR}/{config['traffic_2024_clean']}"
    output:
        motor_vehicles_plot=f"{PLOTS_DIR}/{config['motor_vehicles_plot']}",
        passenger_cars_plot=f"{PLOTS_DIR}/{config['passenger_cars_plot']}",
        trucks_plot=f"{PLOTS_DIR}/{config['trucks_plot']}"
    params:
        base_dir=project_root,
        years=config["analysis_years"]
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=2048,
        runtime=600  # 10 minutes
    log:
        f"{LOGS_DIR}/visualize_traffic_data.log"
    shell:
        """
        echo "Creating traffic visualizations for years: {params.years}" > {log}
        cd "{src_path}/traffic"
        python cli_traffic.py --base_dir "{params.base_dir}" visualize --years {params.years} >> {log} 2>&1
        echo "Traffic visualization completed successfully" >> {log}
        """