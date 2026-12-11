import pandas as pd

def load_data(traffic_file, weather_file, air_file):

    traffic = pd.read_csv(traffic_file)
    weather = pd.read_csv(weather_file)
    air = pd.read_csv(air_file)

    # Convert timestamps
    for df in [traffic, weather, air]:
        df["Timestamp"] = pd.to_datetime(
            df["Timestamp"], errors="coerce"
        )

    # Merge datasets
    data = traffic.merge(
        weather, on="Timestamp", how="inner"
    )

    data = data.merge(
        air, on="Timestamp", how="inner"
    )

    data = data.sort_values("Timestamp")
    data = data.dropna(subset=["Timestamp"])
    data = data.ffill().bfill()

    return data
