# Air Quality Data Description

This folder contains hourly measurements of air pollutants from the Berliner Luftgütemessnetz. The data is sourced from:

https://luftdaten.berlin.de/pollution/overview

We selected three representative years for this project: **2018**, **2021**, and **2024**, to study changes in air quality before, during, and after the COVID-19 pandemic. Each dataset covers the full calendar year with hourly granularity from `01.01.YYYY 00:00` to `31.12.YYYY 23:00`.

## Included Pollutants

This dataset includes the following pollutants, all measured at approximately 3.5–4 meters above ground using automatic instruments:

- `PM10`: Particulate matter < 10 µm
- `PM2.5`: Particulate matter < 2.5 µm
- `NO₂`: Nitrogen dioxide
- `NO`: Nitric oxide
- `NOₓ`: Total nitrogen oxides
- `O₃`: Ozone
- `CO`: Carbon monoxide

**Excluded pollutants:**  
The following pollutants were excluded due to incomplete time coverage:

- `CHB`
- `SO₂`
- `CHT`

## CSV Data Format

For each pollutant, there are three CSV files - one for each year (2018, 2021, and 2024), organized as:

- Timestamps in hourly resolution (MEZ)
- Column headers indicate station identifiers (e.g. `010 Wedding`, `027 Marienfelde`)
- Row values represent pollutant concentrations in micrograms per cubic meter (µg/m³)

The files are structured as time series, with each column representing one monitoring station.

## Data Licensing and Access

The data is published by **Land Berlin** under the legal framework of the **39. BImSchV** (39th Ordinance on the Implementation of the Federal Immission Control Act).

It is openly available through:

- Direct CSV downloads
- REST API (see [https://luftdaten.berlin.de](https://luftdaten.berlin.de) for documentation)

**Note:** All data is subject to ongoing quality control and may be retrospectively corrected.
