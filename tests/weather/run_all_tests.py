"""
Simple Test Runner for Weather Data Analysis
"""
import os
import sys
import subprocess


def run_all_tests():
    """Run all test files in sequence."""
    test_files = [
        'test_weather_cli.py',
        'test_file_preprocessing.py',
        'test_data_preprocessing.py',
        'test_data_statistics.py',
    ]

    print("🧪 Running All Weather Tests")
    print("=" * 40)

    for test_file in test_files:
        if os.path.exists(test_file):
            print(f"\n▶️  Running {test_file}")
            result = subprocess.run([sys.executable, test_file])

            if result.returncode != 0:
                print(f"❌ {test_file} failed!")
                return False
            else:
                print(f"✅ {test_file} passed!")
        else:
            print(f"⚠️  {test_file} not found!")

    print("\n🎉 All tests completed!")
    return True


if __name__ == '__main__':
    success = run_all_tests()
    if not success:
        sys.exit(1)
