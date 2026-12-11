from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def perform_clustering(data):

    columns = [
        "PM2.5_Level",
        "NO2_Level",
        "Traffic_Volume_Count",
        "Wind_Speed_kmh"
    ]

    features = data[columns].copy()

    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(features)

    model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    data = data.copy()
    data["Cluster"] = model.fit_predict(scaled_data)

    return data
