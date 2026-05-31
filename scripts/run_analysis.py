"""CLI script to generate data, merge, and optionally train models."""
import argparse
import os

from src.glasgow_electricity.data.weather import generate_weather
from src.glasgow_electricity.data.energy import generate_energy
from src.glasgow_electricity.preprocessing import merge_datasets


def main():
    parser = argparse.ArgumentParser(description='Generate Glasgow datasets and run a small analysis')
    parser.add_argument('--out-dir', default='data', help='Directory to save CSV outputs')
    parser.add_argument('--save-csv', action='store_true', help='Save generated CSV files')
    args = parser.parse_args()

    out_dir = args.out_dir
    os.makedirs(out_dir, exist_ok=True)

    print('Generating weather data...')
    df_weather = generate_weather()
    print('Generating energy data...')
    df_energy = generate_energy()

    print('Merging datasets...')
    df_joined, df_encoded = merge_datasets(df_weather, df_energy)

    if args.save_csv:
        weather_path = os.path.join(out_dir, 'weather.csv')
        energy_path = os.path.join(out_dir, 'energy.csv')
        joined_path = os.path.join(out_dir, 'joined.csv')
        df_weather.to_csv(weather_path, index=False)
        df_energy.to_csv(energy_path, index=False)
        df_joined.to_csv(joined_path, index=False)
        print(f'Saved CSVs to {out_dir}')

    print('Done.')


if __name__ == '__main__':
    main()
