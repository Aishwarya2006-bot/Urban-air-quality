from sklearn.ensemble import RandomForestRegressor

def forecast_pollution(data):

    features = [
        "Traffic_Volume_Count",
        "Wind_Speed_kmh",
        "Temperature_C",
        "NO2_Level"
    ]

    target = "PM2.5_Level"

    clean = data[features + [target]].dropna()

    if len(clean) < 10:
        raise ValueError("At least 10 valid records are required.")

    X = clean[features]
    y = clean[target]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(X, y)

    predictions = model.predict(X)

    return predictions
