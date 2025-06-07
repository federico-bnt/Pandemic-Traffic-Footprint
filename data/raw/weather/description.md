# Weather Data Description

This folder contains raw hourly weather measurements obtained from the Deutscher Wetterdienst (DWD). The data originates from station 399 (Berlin-Alexanderplatz) and was accessed via the official open data FTP server:

https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate_urban/hourly/

The data was downloaded as ZIP archives from the `recent/` directories within the relevant measurement categories and extracted into `.txt` files.

## Included Weather Variables

Four datasets were selected due to their relevance for correlation analysis with air pollution and traffic conditions:

### 1. Air Temperature

**File:** `produkt_air_temperature_399_akt.txt`  
**Variables:**

- `LUFTTEMPERATUR`: Air temperature (°C)
- `REL_FEUCHTE`: Relative humidity (%)
- `STRAHLUNGSTEMPERATUR`: Radiation-equivalent surface temperature (°C)

### 2. Precipitation

**File:** `produkt_precipitation_399_akt.txt`  
**Variable:**

- `NIEDERSCHLAGSHOEHE`: Precipitation height (mm)  
  _Note: Extended sequences of zeros are expected during dry periods._

### 3. Sunshine Duration

**File:** `produkt_sun_399_akt.txt`  
**Variables:**

- `SONNENSCHEINDAUER`: Sunshine duration (minutes)
- `GLOBAL_KW_J`: Global radiation (ignored when value is `-9999.9`)

### 4. Wind

**File:** `produkt_wind_399_akt.txt`  
**Variables:**

- `WINDGESCHWINDIGKEIT`: Wind speed (m/s)
- `WINDRICHTUNG`: Wind direction (degrees, meteorological convention)

## Data Format and Quality

- Values are separated by semicolons (`;`)
- Each record ends with `eor`
- Missing or invalid values are represented by `-9999.9`
- Timestamps follow the format `YYYYMMDDhh`  
  _(e.g., `2015080201` = 2nd August 2015, 01:00)_

## Time Coverage

The dataset covers the period from **August 2015 to June 2025**, based on available hourly measurements from the DWD FTP source.
