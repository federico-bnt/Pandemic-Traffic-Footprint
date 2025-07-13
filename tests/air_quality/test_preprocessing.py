import unittest
import pandas as pd
import numpy as np
import tempfile
from pathlib import Path
import os
import sys

# Ensure src/ is in the Python path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))

from air_quality.preprocessing import load_csv_file, get_file_list, create_master_dataset, preprocess_data

class TestPreprocessing(unittest.TestCase):
    def test_load_csv_file_returns_dataframe(self):
        # Simulate a CSV file
        with tempfile.NamedTemporaryFile('w+', suffix='.csv', delete=False) as tmp:
            tmp.write('datetime;117 Schildhornstraße;010 Wedding\n')
            tmp.write('NO2;NO2\n')
            tmp.write('µg/m³;µg/m³\n')
            tmp.write('meta;meta\n')
            tmp.write('01.01.2021 00:00;10;20\n')
            tmp.write('01.01.2021 01:00;15;25\n')
            tmp.flush()
            tmp_path = Path(tmp.name)
        df = load_csv_file(tmp_path)
        self.assertIsInstance(df, pd.DataFrame)
        self.assertIn('datetime', df.columns)
        tmp_path.unlink()

    def test_get_file_list(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmpdir_path = Path(tmpdir)
            # Create dummy files
            for i in range(2):
                (tmpdir_path / f'ber_NO2_2021{i}.csv').touch()
            files = get_file_list(tmpdir_path)
            self.assertEqual(len(files), 2)

    def test_create_master_dataset(self):
        # Use two small DataFrames
        df1 = pd.DataFrame({'datetime': pd.date_range('2021-01-01', periods=2, freq='H'), '117 Schildhornstraße': [10, 20]})
        df1.attrs['pollutant'] = 'NO2'
        df1.attrs['unit'] = 'µg/m³'
        df1.attrs['file_path'] = 'ber_NO2_2021.csv'
        df2 = pd.DataFrame({'datetime': pd.date_range('2021-01-01', periods=2, freq='H'), '010 Wedding': [30, 40]})
        df2.attrs['pollutant'] = 'PM10'
        df2.attrs['unit'] = 'µg/m³'
        df2.attrs['file_path'] = 'ber_PM10_2021.csv'
        # Patch load_csv_file to return these
        def fake_load_csv_file(path):
            if 'NO2' in str(path):
                return df1
            else:
                return df2
        files = [Path('ber_NO2_2021.csv'), Path('ber_PM10_2021.csv')]
        import air_quality.preprocessing as prep
        orig = prep.load_csv_file
        prep.load_csv_file = fake_load_csv_file
        master_df = prep.create_master_dataset(files)
        prep.load_csv_file = orig
        self.assertIsInstance(master_df, pd.DataFrame)
        self.assertIn('value', master_df.columns)
        self.assertIn('pollutant', master_df.columns)

    def test_preprocess_data(self):
        df = pd.DataFrame({
            'datetime': pd.date_range('2021-01-01', periods=4, freq='H'),
            'value': [10, -5, 1000, 20],
            'pollutant': ['NO2', 'NO2', 'NO2', 'NO2'],
            'year': [2021]*4
        })
        processed = preprocess_data(df)
        self.assertIsInstance(processed, pd.DataFrame)
        self.assertTrue((processed['value'] >= 0).all())
        self.assertIn('month', processed.columns)
        self.assertIn('season', processed.columns)

if __name__ == '__main__':
    unittest.main()