from src.glasgow_electricity.data.weather import generate_weather
from src.glasgow_electricity.data.energy import generate_energy


def test_generate_weather():
    # limit to 100 days to keep test data small
    df = generate_weather(start='2010-01-01', end='2010-04-10')
    assert not df.empty
    assert 'date' in df.columns
    assert 'cloud_cover' in df.columns


def test_generate_energy():
    # use 6 days across boroughs (~90 rows) to keep test dataset <=100 records
    df = generate_energy(start='2011-01-01', end='2011-01-06')
    assert not df.empty
    assert 'date' in df.columns
    assert 'MWH' in df.columns
