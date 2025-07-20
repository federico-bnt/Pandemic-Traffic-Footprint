"""
Air Quality Data Processing Subworkflow
========================================

This Snakemake workflow processes air quality data through preprocessing,
analysis, and visualization stages with comprehensive testing and logging.

Author: Research Software Engineering Team
Date: 2025-07-14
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
configfile: os.path.join(workflow_dir, "config", "config_air_quality.yaml")

# Define wildcard constraints
wildcard_constraints:
    dataset="air_quality"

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
rule all_air_quality:
    input:
        # Testing outputs
        f"{LOGS_DIR}/air_quality_tests.log",
        # Preprocessing outputs
        f"{PROCESSED_DATA_DIR}/{config['processed_file_name']}",
        # Analysis outputs
        f"{RESULTS_DIR}/{config['summary_stats_file']}",
        f"{RESULTS_DIR}/{config['quality_report_file']}",
        # Visualization outputs
        f"{PLOTS_DIR}/pollutant_comparison_boxplots.png",
        f"{PLOTS_DIR}/seasonal_patterns.png",
        f"{PLOTS_DIR}/hourly_patterns.png",
        f"{PLOTS_DIR}/pollutant_correlations.png",
        f"{PLOTS_DIR}/{config['correlation_matrix_file']}"

# Rule to run tests before any processing
rule run_air_quality_tests:
    output:
        log_file=f"{LOGS_DIR}/air_quality_tests.log"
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
        echo "Running air quality tests..." > {log}
        echo "Test directory: {params.test_dir}" >> {log}
        cd "{params.test_dir}"
        python -m pytest -v test_*.py > "{output.log_file}" 2>&1
        echo "Tests completed successfully" >> {log}
        """

# Rule to preprocess raw air quality data
rule preprocess_air_quality:
    input:
        test_log=f"{LOGS_DIR}/air_quality_tests.log"
    output:
        processed_data=f"{PROCESSED_DATA_DIR}/{config['processed_file_name']}"
    params:
        raw_data_dir=RAW_DATA_DIR,
        processed_data_dir=PROCESSED_DATA_DIR,
        src_path=src_path
    conda:
        CONDA_ENV
    threads: config["threads"]
    resources:
        mem_mb=lambda wildcards, attempt: attempt * 4096,  # Scale memory with attempts
        runtime=1800  # 30 minutes
    log:
        f"{LOGS_DIR}/preprocess_air_quality.log"
    shell:
        """
        echo "Starting air quality data preprocessing..." > {log}
        echo "Input directory: {params.raw_data_dir}" >> {log}
        echo "Output file: {output.processed_data}" >> {log}
        
        python -c "
import sys
sys.path.insert(0, '{params.src_path}')
from air_quality.cli_air import cmd_preprocess
from pathlib import Path
import argparse

# Create mock args object
args = argparse.Namespace()
args.raw_data_dir = '{params.raw_data_dir}'
args.processed_data_dir = '{params.processed_data_dir}'

try:
    cmd_preprocess(args)
    print('Preprocessing completed successfully')
except Exception as e:
    print(f'Error during preprocessing: {{e}}')
    sys.exit(1)
" >> {log} 2>&1
        
        echo "Preprocessing completed" >> {log}
        """

# Rule to perform data quality analysis
rule analyze_air_quality:
    input:
        processed_data=f"{PROCESSED_DATA_DIR}/{config['processed_file_name']}"
    output:
        summary_stats=f"{RESULTS_DIR}/{config['summary_stats_file']}",
        quality_report=f"{RESULTS_DIR}/{config['quality_report_file']}"
    params:
        raw_data_dir=RAW_DATA_DIR,
        results_dir=RESULTS_DIR,
        src_path=src_path
    conda:
        CONDA_ENV
    threads: config["threads"]
    resources:
        mem_mb=6144,
        runtime=1200  # 20 minutes
    log:
        f"{LOGS_DIR}/analyze_air_quality.log"
    shell:
        """
        echo "Starting air quality data analysis..." > {log}
        echo "Input file: {input.processed_data}" >> {log}
        echo "Output directory: {params.results_dir}" >> {log}
        
        python -c "
import sys
sys.path.insert(0, '{params.src_path}')
from air_quality.cli_air import cmd_analyze
from pathlib import Path
import argparse

# Create mock args object
args = argparse.Namespace()
args.raw_data_dir = '{params.raw_data_dir}'
args.results_dir = '{params.results_dir}'

try:
    cmd_analyze(args)
    print('Analysis completed successfully')
except Exception as e:
    print(f'Error during analysis: {{e}}')
    sys.exit(1)
" >> {log} 2>&1
        
        echo "Analysis completed" >> {log}
        """

# Rule to generate visualizations
rule visualize_air_quality:
    input:
        processed_data=f"{PROCESSED_DATA_DIR}/{config['processed_file_name']}"
    output:
        pollutant_comparison=f"{PLOTS_DIR}/pollutant_comparison_boxplots.png",
        seasonal_patterns=f"{PLOTS_DIR}/seasonal_patterns.png",
        hourly_patterns=f"{PLOTS_DIR}/hourly_patterns.png",
        correlations=f"{PLOTS_DIR}/pollutant_correlations.png",
        correlation_matrix=f"{PLOTS_DIR}/{config['correlation_matrix_file']}"
    params:
        raw_data_dir=RAW_DATA_DIR,
        plots_dir=PLOTS_DIR,
        src_path=src_path
    conda:
        CONDA_ENV
    threads: 2
    resources:
        mem_mb=4096,
        runtime=900  # 15 minutes
    log:
        f"{LOGS_DIR}/visualize_air_quality.log"
    shell:
        """
        echo "Starting air quality data visualization..." > {log}
        echo "Input file: {input.processed_data}" >> {log}
        echo "Output directory: {params.plots_dir}" >> {log}
        
        python -c "
import sys
sys.path.insert(0, '{params.src_path}')
from air_quality.cli_air import cmd_visualize
from pathlib import Path
import argparse

# Create mock args object
args = argparse.Namespace()
args.raw_data_dir = '{params.raw_data_dir}'
args.output_dir = '{params.plots_dir}'

try:
    cmd_visualize(args)
    print('Visualization completed successfully')
except Exception as e:
    print(f'Error during visualization: {{e}}')
    sys.exit(1)
" >> {log} 2>&1
        
        echo "Visualization completed" >> {log}
        """

# Rule for data quality assessment
rule quality_check:
    input:
        processed_data=f"{PROCESSED_DATA_DIR}/{config['processed_file_name']}"
    output:
        quality_report=f"{LOGS_DIR}/data_quality_check.log"
    params:
        src_path=src_path,
        min_completeness=config['min_data_completeness']
    conda:
        CONDA_ENV
    threads: 1
    resources:
        mem_mb=2048,
        runtime=300  # 5 minutes
    log:
        f"{LOGS_DIR}/quality_check.log"
    shell:
        """
        echo "Performing data quality checks..." > {log}
        
        python -c "
import sys
sys.path.insert(0, '{params.src_path}')
import pandas as pd
from pathlib import Path

# Load processed data
df = pd.read_csv('{input.processed_data}')

# Basic quality checks
total_rows = len(df)
missing_data = df.isnull().sum()
data_completeness = 1 - (missing_data.sum() / (df.shape[0] * df.shape[1]))

print(f'Dataset shape: {{df.shape}}')
print(f'Data completeness: {{data_completeness:.2%}}')
print(f'Missing values per column:')
for col, missing in missing_data.items():
    if missing > 0:
        print(f'  {{col}}: {{missing}} ({{missing/total_rows:.2%}})')

# Check against thresholds
min_completeness = {params.min_completeness}
if data_completeness < min_completeness:
    print(f'WARNING: Data completeness {{data_completeness:.2%}} below threshold {{min_completeness:.2%}}')
else:
    print(f'PASS: Data completeness meets threshold')

print('Quality check completed')
" > {output.quality_report} 2>&1
        
        echo "Quality check completed" >> {log}
        """

# Clean up rule (optional)
rule clean_air_quality:
    params:
        logs_dir=LOGS_DIR,
        processed_data_dir=PROCESSED_DATA_DIR,
        results_dir=RESULTS_DIR,
        plots_dir=PLOTS_DIR
    conda:
        CONDA_ENV
    log:
        f"{LOGS_DIR}/clean.log"
    shell:
        """
        echo "Cleaning up temporary files..." > {log}
        rm -rf {params.logs_dir}/*.log
        rm -rf {params.processed_data_dir}/*
        rm -rf {params.results_dir}/*
        rm -rf {params.plots_dir}/*
        echo "Cleanup completed" >> {log}
        """

# Help rule
rule help_air_quality:
    params:
        logs_dir=LOGS_DIR
    conda:
        CONDA_ENV
    log:
        f"{LOGS_DIR}/help.log"
    shell:
        """
        echo "Air Quality Data Processing Workflow" | tee {log}
        echo "====================================" | tee -a {log}
        echo "" | tee -a {log}
        echo "Available targets:" | tee -a {log}
        echo "  all                 - Run complete workflow" | tee -a {log}
        echo "  run_tests          - Run pytest tests" | tee -a {log}
        echo "  preprocess_air_quality - Preprocess raw data" | tee -a {log}
        echo "  analyze_air_quality    - Perform data analysis" | tee -a {log}
        echo "  visualize_air_quality  - Generate visualizations" | tee -a {log}
        echo "  quality_check      - Perform data quality assessment" | tee -a {log}
        echo "  clean              - Clean up output files" | tee -a {log}
        echo "  help               - Show this help message" | tee -a {log}
        echo "" | tee -a {log}
        echo "Configuration file: config/config_air_quality.yaml" | tee -a {log}
        echo "Log files: {params.logs_dir}/" | tee -a {log}
        """
