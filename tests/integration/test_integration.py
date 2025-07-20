"""
Test script for integration module.
"""

import sys
import os
import tempfile
import pandas as pd
import numpy as np

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

def create_test_air_quality_data():
    """Create sample air quality data for testing (matching screenshot structure)."""
    dates = pd.date_range('2021-01-01', '2021-01-03', freq='h')
    
    # Create long format data with pollutant/value structure
    data_rows = []
    pollutants = ['PM2.5', 'NO2', 'O3']
    
    for date in dates:
        for pollutant in pollutants:
            data_rows.append({
                'datetime': date,
                'year': date.year,
                'month': date.month, 
                'hour': date.hour,
                'pollutant': pollutant,
                'value': np.random.normal(25 if pollutant == 'PM2.5' else 40, 5),
                'station': 'test_station',
                'pandemic_period': 'During pandemic'
            })
    
    return pd.DataFrame(data_rows)

def create_test_traffic_data():
    """Create sample traffic data for testing (matching screenshot structure)."""
    dates = pd.date_range('2021-01-01', '2021-01-03', freq='h')
    data = {
        'mq_name': ['test_location'] * len(dates),
        'year': dates.year,
        'month': dates.month,
        'day': dates.day,
        'hour': dates.hour,
        'q_kfz_det_hr': np.random.normal(1000, 200, len(dates)),  # Total vehicles
        'v_kfz_det_hr': np.random.normal(50, 10, len(dates)),      # Speed
        'q_pkw_det_hr': np.random.normal(800, 150, len(dates)),   # Cars
        'v_pkw_det_hr': np.random.normal(52, 8, len(dates)),      # Car speed
        'q_lkw_det_hr': np.random.normal(200, 50, len(dates)),    # Trucks
        'v_lkw_det_hr': np.random.normal(45, 5, len(dates))       # Truck speed
    }
    return pd.DataFrame(data)

def create_test_weather_data():
    """Create sample weather data for testing (matching screenshot structure)."""
    dates = pd.date_range('2021-01-01', '2021-01-03', freq='h')
    data = {
        'MESS_DATUM_WS_ID': ['test_station'] * len(dates),
        'year': dates.year,
        'month': dates.month,
        'day': dates.day,
        'hour': dates.hour,
        'TT_TU': np.random.normal(10, 5, len(dates)),    # Temperature
        'RF_TU': np.random.normal(60, 15, len(dates)),   # Humidity
        'P_TU': np.random.normal(1013, 10, len(dates)),  # Pressure
        'FF_TU': np.random.normal(15, 5, len(dates))     # Wind speed
    }
    return pd.DataFrame(data)

def test_integration():
    """Test the integration functionality."""
    print("Testing integration module...")
    
    try:
        from integration.master_dataset import (
            create_datetime_column,
            prepare_air_quality_data,
            prepare_traffic_data, 
            prepare_weather_data,
            create_master_dataset
        )
        
        # Create test data with realistic structures
        air_df = create_test_air_quality_data()
        traffic_df = create_test_traffic_data()
        weather_df = create_test_weather_data()
        
        print(f"✓ Created test data:")
        print(f"  Air quality shape: {air_df.shape} (long format with pollutants)")
        print(f"  Traffic shape: {traffic_df.shape} (with mq_name, day/month/year/hour)")
        print(f"  Weather shape: {weather_df.shape} (with MESS_DATUM_WS_ID)")
        
        # Test datetime creation from components
        print("✓ Testing datetime column creation...")
        test_df = pd.DataFrame({'year': [2021], 'month': [1], 'day': [15], 'hour': [12]})
        result_df = create_datetime_column(test_df)
        assert 'datetime' in result_df.columns
        assert not pd.isna(result_df['datetime'].iloc[0])
        
        # Save test data to temporary files
        with tempfile.TemporaryDirectory() as tmpdir:
            air_path = os.path.join(tmpdir, 'air.csv')
            traffic_path = os.path.join(tmpdir, 'traffic.csv')
            weather_path = os.path.join(tmpdir, 'weather.csv')
            master_path = os.path.join(tmpdir, 'master.csv')
            
            air_df.to_csv(air_path, index=False)
            traffic_df.to_csv(traffic_path, index=False)
            weather_df.to_csv(weather_path, index=False)
            
            print("✓ Testing data preparation functions...")
            
            # Test air quality preparation (should pivot pollutants)
            air_prepared = prepare_air_quality_data(air_path)
            print(f"  Air quality prepared shape: {air_prepared.shape}")
            print(f"  Air quality columns: {list(air_prepared.columns)}")
            assert any('air_quality_' in col for col in air_prepared.columns), "Air quality columns should have prefix"
            
            # Test traffic preparation (should create datetime from components)
            traffic_prepared = prepare_traffic_data([traffic_path])
            print(f"  Traffic prepared shape: {traffic_prepared.shape}")
            print(f"  Traffic columns: {list(traffic_prepared.columns)}")
            assert any('traffic_' in col for col in traffic_prepared.columns), "Traffic columns should have prefix"
            assert 'datetime' in traffic_prepared.columns, "Traffic should have datetime column"
            
            # Test weather preparation
            weather_prepared = prepare_weather_data(weather_path)
            print(f"  Weather prepared shape: {weather_prepared.shape}")
            print(f"  Weather columns: {list(weather_prepared.columns)}")
            assert any('weather_' in col for col in weather_prepared.columns), "Weather columns should have prefix"
            
            print("✓ Testing master dataset creation...")
            master_df = create_master_dataset(
                air_quality_path=air_path,
                traffic_paths=[traffic_path],
                weather_path=weather_path,
                output_path=master_path
            )
            
            print(f"  Master dataset shape: {master_df.shape}")
            print(f"  Master dataset columns: {list(master_df.columns)}")
            
            # Verify integration worked
            assert 'datetime' in master_df.columns, "Master dataset should have datetime"
            assert 'pandemic_period' in master_df.columns, "Should have pandemic period labels"
            assert any('air_quality_' in col for col in master_df.columns), "Should have air quality data"
            assert any('traffic_' in col for col in master_df.columns), "Should have traffic data"
            assert any('weather_' in col for col in master_df.columns), "Should have weather data"
            
            # Verify file was created
            assert os.path.exists(master_path), "Master dataset file should be created"
            
            # Test that we have data for the expected time period
            assert len(master_df) > 0, "Master dataset should not be empty"
            
        print("✓ All integration tests passed!")
        print("✓ Key improvements:")
        print("  - Handles long-format air quality data with pollutant pivoting")
        print("  - Creates datetime from traffic data components (day/month/year/hour)")
        print("  - Focuses on key pollutants to avoid multicollinearity")
        print("  - Robust error handling for datetime creation")
        print("  - Cross-domain variable prefixing for clarity")
        
        return True
        
    except Exception as e:
        print(f"✗ Integration test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_integration()
    sys.exit(0 if success else 1)
