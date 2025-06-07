# Traffic Data Description

This folder contains hourly traffic measurement data from Berlin, sourced from the Digitale Plattform Stadtverkehr Berlin. The dataset is published under the license:

**Datenlizenz Deutschland – Namensnennung – Version 2.0 (dl-de/by-2.0)**  
https://www.govdata.de/dl-de/by-2-0

**Data Source:**  
https://api.viz.berlin.de/daten/verkehrsdetektion

For this project, we selected data for the years **2018**, **2021**, and **2024**, to analyze traffic behavior before, during, and after the COVID-19 pandemic.

## File Format

- All files are uncompressed `.csv` files, originally downloaded as `.csv.gz` archives.
- Files are provided in monthly intervals.
- Each file contains hourly traffic measurements for all active detectors.
- Only lane-level detector data (`Detektoren`) is included. Aggregated data by road segments (`Messquerschnitt`) was not used.

## Detektoren (Individual Lane Detectors)

Each record corresponds to one traffic detector (one lane on a specific street segment).

### Columns:

- `detid_15`: 15-digit detector ID
- `tag`: Date (format: YYYY-MM-DD)
- `stunde`: Hour of the day (integer; e.g. 8 = 08:00–08:59)
- `qualitaet`: Data quality score between 0.0 and 1.0 (values below 0.75 are considered unreliable and excluded from analysis)

### Vehicle Counts:

- `q_kfz_det_hr`: Total motor vehicles
- `q_pkw_det_hr`: Passenger cars
- `q_lkw_det_hr`: Trucks

### Average Speeds (in km/h):

- `v_kfz_det_hr`: All motor vehicles
- `v_pkw_det_hr`: Passenger cars
- `v_lkw_det_hr`: Trucks

## Metadata

The file `traffic_sensor_locations.xlsx` provides metadata required for spatial and structural interpretation of detector IDs.

### Sheet: DET

- Maps each `detid_15` to a corresponding `mq_id_15` (Messquerschnitt ID)
- Includes the lane position (column `LANE`) such as `HF_R` (right lane of main road)

### Sheet: MQ (not used directly, but informative)

- Describes each `mq_id_15` road segment:
  - `MQ_SHORT_NAME`: Label
  - `POSITION` and `POSITION_DETAIL`: Street name and segment description
  - `DIRECTION` and `ORIENTATION`: Traffic flow direction
  - `X_GK4`, `Y_GK4`: Gauss-Krüger coordinates
  - `ANZAHL_DET`: Number of detectors in the segment
