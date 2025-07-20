"""
Weather Data Processing Workflow - Tests First Approach
"""

import os
import sys
from pathlib import Path

# Get the directory where this Snakefile is located (rules directory)
RULES_DIR = os.path.dirname(workflow.snakefile)
# Get the workflow directory (parent of rules) - THIS IS WHERE WE WANT LOGS
WORKFLOW_DIR = os.path.dirname(RULES_DIR)
# Get the project root (parent of workflow)
PROJECT_ROOT = os.path.dirname(WORKFLOW_DIR)

# Add src to Python path
src_path = os.path.join(PROJECT_ROOT, 'src')
sys.path.insert(0, src_path)

configfile: os.path.join(WORKFLOW_DIR, "config", "config_weather.yaml")

# Define paths relative to project root for data
RAW_DATA_DIR = os.path.join(PROJECT_ROOT, "data", "raw", "weather")
PROCESSED_DATA_DIR = os.path.join(PROJECT_ROOT, "data", "processed", "weather")
RESULTS_DIR = os.path.join(PROJECT_ROOT, "results", "weather_eda")
PLOTS_DIR = os.path.join(PROJECT_ROOT, "results", "weather_eda", "plots")

# Define logs and snakemake directories in the WORKFLOW directory
LOGS_DIR = os.path.join(WORKFLOW_DIR, "logs")
SNAKEMAKE_DIR = os.path.join(WORKFLOW_DIR, ".snakemake")
TESTS_DIR = os.path.join(PROJECT_ROOT, "tests", "weather")

# Ensure directories exist
os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(PLOTS_DIR, exist_ok=True)
os.makedirs(LOGS_DIR, exist_ok=True)

# For shell commands, we need relative paths from src/weather
def get_relative_path_from_src_weather(abs_path):
    """Convert absolute path to relative path from src/weather directory"""
    src_weather_dir = os.path.join(PROJECT_ROOT, 'src', 'weather')
    return os.path.relpath(abs_path, src_weather_dir)

rule all_weather:
    input:
        os.path.join(PROCESSED_DATA_DIR, "merged_weather_data.csv"),
        os.path.join(RESULTS_DIR, "air_temperature_humidity_t_and_cohens_summary.csv"),
        os.path.join(RESULTS_DIR, "precipitation_height_t_and_cohens_summary.csv"),
        os.path.join(RESULTS_DIR, "wind_speed_t_and_cohens_summary.csv"),
        os.path.join(PLOTS_DIR, "annual_air_temperature_humidity_analysis.png"),
        os.path.join(PLOTS_DIR, "annual_precipitation_analysis.png"),
        os.path.join(PLOTS_DIR, "annual_wind_speed_analysis.png")

# TESTS RUN FIRST - All other rules depend on tests passing
rule run_weather_tests:
    output:
        os.path.join(LOGS_DIR, "tests_passed.txt")
    log:
        os.path.join(LOGS_DIR, "run_tests.log")
    shell:
        """
        cd {TESTS_DIR} && \
        python run_all_tests.py > {log} 2>&1 && \
        echo "All weather tests passed successfully" > {output}
        """

# Preprocessing depends on tests passing
rule preprocess_weather:
    input:
        os.path.join(LOGS_DIR, "tests_passed.txt")  # TESTS MUST PASS FIRST
    output:
        os.path.join(PROCESSED_DATA_DIR, "merged_weather_data.csv")
    params:
        raw_dir=lambda wildcards: get_relative_path_from_src_weather(RAW_DATA_DIR),
        processed_dir=lambda wildcards: get_relative_path_from_src_weather(PROCESSED_DATA_DIR),
        years=lambda wildcards: " ".join(map(str, config["analysis_years"]))
    log:
        os.path.join(LOGS_DIR, "preprocess.log")
    shell:
        """
        cd {src_path}/weather && \
        python cli.py preprocess \
            --raw-dir {params.raw_dir} \
            --processed-dir {params.processed_dir} \
            --years {params.years} \
        > {log} 2>&1
        """

# All analysis rules depend on preprocessing (which depends on tests)
rule analyze_air:
    input:
        os.path.join(PROCESSED_DATA_DIR, "merged_weather_data.csv")
    output:
        os.path.join(RESULTS_DIR, "air_temperature_humidity_t_and_cohens_summary.csv"),
        os.path.join(PLOTS_DIR, "annual_air_temperature_humidity_analysis.png")
    params:
        processed_dir=lambda wildcards: get_relative_path_from_src_weather(PROCESSED_DATA_DIR),
        results_dir=lambda wildcards: get_relative_path_from_src_weather(RESULTS_DIR),
        years=lambda wildcards: " ".join(map(str, config["analysis_years"]))
    log:
        os.path.join(LOGS_DIR, "analyze_air.log")
    shell:
        """
        cd {src_path}/weather && \
        python cli.py air \
            --processed-dir {params.processed_dir} \
            --results-dir {params.results_dir} \
            --years {params.years} \
        > {log} 2>&1
        """

rule analyze_precipitation:
    input:
        os.path.join(PROCESSED_DATA_DIR, "merged_weather_data.csv")
    output:
        os.path.join(RESULTS_DIR, "precipitation_height_t_and_cohens_summary.csv"),
        os.path.join(PLOTS_DIR, "annual_precipitation_analysis.png")
    params:
        processed_dir=lambda wildcards: get_relative_path_from_src_weather(PROCESSED_DATA_DIR),
        results_dir=lambda wildcards: get_relative_path_from_src_weather(RESULTS_DIR),
        years=lambda wildcards: " ".join(map(str, config["analysis_years"]))
    log:
        os.path.join(LOGS_DIR, "analyze_precipitation.log")
    shell:
        """
        cd {src_path}/weather && \
        python cli.py precipitation \
            --processed-dir {params.processed_dir} \
            --results-dir {params.results_dir} \
            --years {params.years} \
        > {log} 2>&1
        """

rule analyze_wind:
    input:
        os.path.join(PROCESSED_DATA_DIR, "merged_weather_data.csv")
    output:
        os.path.join(RESULTS_DIR, "wind_speed_t_and_cohens_summary.csv"),
        os.path.join(PLOTS_DIR, "annual_wind_speed_analysis.png")
    params:
        processed_dir=lambda wildcards: get_relative_path_from_src_weather(PROCESSED_DATA_DIR),
        results_dir=lambda wildcards: get_relative_path_from_src_weather(RESULTS_DIR),
        years=lambda wildcards: " ".join(map(str, config["analysis_years"]))
    log:
        os.path.join(LOGS_DIR, "analyze_wind.log")
    shell:
        """
        cd {src_path}/weather && \
        python cli.py wind \
            --processed-dir {params.processed_dir} \
            --results-dir {params.results_dir} \
            --years {params.years} \
        > {log} 2>&1
        """

# Standalone rules for specific use cases
rule complete_analysis:
    input:
        os.path.join(LOGS_DIR, "tests_passed.txt")  # TESTS MUST PASS FIRST
    output:
        os.path.join(LOGS_DIR, "complete_analysis_done.txt")
    params:
        raw_dir=lambda wildcards: get_relative_path_from_src_weather(RAW_DATA_DIR),
        processed_dir=lambda wildcards: get_relative_path_from_src_weather(PROCESSED_DATA_DIR),
        results_dir=lambda wildcards: get_relative_path_from_src_weather(RESULTS_DIR),
        years=lambda wildcards: " ".join(map(str, config["analysis_years"]))
    log:
        os.path.join(LOGS_DIR, "complete_analysis.log")
    shell:
        """
        cd {src_path}/weather && \
        python cli.py all \
            --raw-dir {params.raw_dir} \
            --processed-dir {params.processed_dir} \
            --results-dir {params.results_dir} \
            --years {params.years} \
        > {log} 2>&1
        echo "Complete analysis finished" > {output}
        """

rule test_only:
    output:
        os.path.join(LOGS_DIR, "tests_only_passed.txt")
    log:
        os.path.join(LOGS_DIR, "test_only.log")
    shell:
        """
        cd {TESTS_DIR} && \
        python run_all_tests.py > {log} 2>&1 && \
        echo "Weather tests completed successfully" > {output}
        """

rule clean_weather:
    shell:
        """
        rm -rf {LOGS_DIR}/*.log
        rm -rf {LOGS_DIR}/*.txt
        rm -rf {PROCESSED_DATA_DIR}/*
        rm -rf {RESULTS_DIR}/*
        rm -rf {PLOTS_DIR}/*
        """
