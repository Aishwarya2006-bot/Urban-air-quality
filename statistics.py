def calculate_correlation(data):
    columns = [
        "Traffic_Volume_Count",
        "Wind_Speed_kmh",
        "Temperature_C",
        "PM2.5_Level",
        "NO2_Level"
    ]

    return data[columns].corr(method="pearson")
