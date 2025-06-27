# Snakemake rule example

rule write_message:
    output:
        config["output_file"]
    shell:
        "echo 'Hello from config!' > {output}"