"""
Weather Data Processing Workflow - Tests First Approach
"""

import os
import sys
from pathlib import Path

# Setup paths
workflow_dir = os.path.dirname(os.path.dirname(workflow.snakefile))
project_root = os.path.abspath(os.path.join(workflow_dir, '..'))
src_path = os.path.join(project_root, 'src')
sys.path.insert(0, src_path)

configfile: "workflow/config/config_weather.yaml"

# Use relative paths from src/weather directory
RAW_DATA_DIR = "../../data/raw/weather"
PROCESSED_DATA_DIR = "../../data/processed/weather"
RESULTS_DIR = "../../results/weather_eda"
PLOTS_DIR = "../../results/weather_eda/plots"
LOGS_DIR = "../../logs/weather"
TESTS_DIR = "../../tests/weather"

# Convert to absolute paths for Snakemake outputs
def to_absolute(rel_path):
    return os.path.abspath(os.path.join(project_root, rel_path.replace("../../", "")))

ABS_PROCESSED_DIR = to_absolute(PROCESSED_DATA_DIR)
ABS_RESULTS_DIR = to_absolute(RESULTS_DIR)
ABS_PLOTS_DIR = to_absolute(PLOTS_DIR)
ABS_LOGS_DIR = to_absolute(LOGS_DIR)
ABS_TESTS_DIR = to_absolute(TESTS_DIR)

# Ensure directories exist
os.makedirs(ABS_PROCESSED_DIR, exist_ok=True)
os.makedirs(ABS_RESULTS_DIR, exist_ok=True)
os.makedirs(ABS_PLOTS_DIR, exist_ok=True)
os.makedirs(ABS_LOGS_DIR, exist_ok=True)

rule all:
    input:
        f"{ABS_PROCESSED_DIR}/merged_weather_data.csv",
        f"{ABS_RESULTS_DIR}/air_temperature_humidity_t_and_cohens_summary.csv",
        f"{ABS_RESULTS_DIR}/precipitation_height_t_and_cohens_summary.csv",
        f"{ABS_RESULTS_DIR}/wind_speed_t_and_cohens_summary.csv",
        f"{ABS_PLOTS_DIR}/annual_air_temperature_humidity_analysis.png",
        f"{ABS_PLOTS_DIR}/annual_precipitation_analysis.png",
        f"{ABS_PLOTS_DIR}/annual_wind_speed_analysis.png"

# TESTS RUN FIRST - All other rules depend on tests passing
rule run_tests:
    output:
        f"{ABS_LOGS_DIR}/tests_passed.txt"
    log:
        f"{ABS_LOGS_DIR}/run_tests.log"
    shell:
        """
        cd {ABS_TESTS_DIR} && \
        python run_all_tests.py > {log} 2>&1 && \
        echo "All weather tests passed successfully" > {output}
        """

# Preprocessing depends on tests passing
rule preprocess_weather:
    input:
        f"{ABS_LOGS_DIR}/tests_passed.txt"  # TESTS MUST PASS FIRST
    output:
        f"{ABS_PROCESSED_DIR}/merged_weather_data.csv"
    params:
        raw_dir=RAW_DATA_DIR,
        processed_dir=PROCESSED_DATA_DIR,
        years=" ".join(map(str, config["analysis_years"]))
    log:
        f"{ABS_LOGS_DIR}/preprocess.log"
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
        f"{ABS_PROCESSED_DIR}/merged_weather_data.csv"
    output:
        f"{ABS_RESULTS_DIR}/air_temperature_humidity_t_and_cohens_summary.csv",
        f"{ABS_PLOTS_DIR}/annual_air_temperature_humidity_analysis.png"
    params:
        processed_dir=PROCESSED_DATA_DIR,
        results_dir=RESULTS_DIR,
        years=" ".join(map(str, config["analysis_years"]))
    log:
        f"{ABS_LOGS_DIR}/analyze_air.log"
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
        f"{ABS_PROCESSED_DIR}/merged_weather_data.csv"
    output:
        f"{ABS_RESULTS_DIR}/precipitation_height_t_and_cohens_summary.csv",
        f"{ABS_PLOTS_DIR}/annual_precipitation_analysis.png"
    params:
        processed_dir=PROCESSED_DATA_DIR,
        results_dir=RESULTS_DIR,
        years=" ".join(map(str, config["analysis_years"]))
    log:
        f"{ABS_LOGS_DIR}/analyze_precipitation.log"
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
        f"{ABS_PROCESSED_DIR}/merged_weather_data.csv"
    output:
        f"{ABS_RESULTS_DIR}/wind_speed_t_and_cohens_summary.csv",
        f"{ABS_PLOTS_DIR}/annual_wind_speed_analysis.png"
    params:
        processed_dir=PROCESSED_DATA_DIR,
        results_dir=RESULTS_DIR,
        years=" ".join(map(str, config["analysis_years"]))
    log:
        f"{ABS_LOGS_DIR}/analyze_wind.log"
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
        f"{ABS_LOGS_DIR}/tests_passed.txt"  # TESTS MUST PASS FIRST
    output:
        f"{ABS_LOGS_DIR}/complete_analysis_done.txt"
    params:
        raw_dir=RAW_DATA_DIR,
        processed_dir=PROCESSED_DATA_DIR,
        results_dir=RESULTS_DIR,
        years=" ".join(map(str, config["analysis_years"]))
    log:
        f"{ABS_LOGS_DIR}/complete_analysis.log"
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
        f"{ABS_LOGS_DIR}/tests_only_passed.txt"
    log:
        f"{ABS_LOGS_DIR}/test_only.log"
    shell:
        """
        cd {ABS_TESTS_DIR} && \
        python run_all_tests.py > {log} 2>&1 && \
        echo "Weather tests completed successfully" > {output}
        """

rule clean:
    shell:
        """
        rm -rf {ABS_LOGS_DIR}/*.log
        rm -rf {ABS_LOGS_DIR}/*.txt
        rm -rf {ABS_PROCESSED_DIR}/*
        rm -rf {ABS_RESULTS_DIR}/*
        rm -rf {ABS_PLOTS_DIR}/*
        """