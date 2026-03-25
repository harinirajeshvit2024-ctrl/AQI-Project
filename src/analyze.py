import pandas as pd

def load_and_analyze():
    # Load the saved data
    df = pd.read_csv("data/aqi_data.csv")

    # Add AQI category labels
    def get_category(aqi):
        if aqi <= 50:
            return "Good"
        elif aqi <= 100:
            return "Moderate"
        elif aqi <= 200:
            return "Poor"
        elif aqi <= 300:
            return "Unhealthy"
        elif aqi <= 400:
            return "Severe"
        else:
            return "Hazardous"

    df["Category"] = df["AQI"].apply(get_category)

    # Sort cities worst to best
    df = df.sort_values("AQI", ascending=False).reset_index(drop=True)
    df["Rank"] = df.index + 1

    # Summary statistics
    print("=== AQI SUMMARY ===")
    print(f"Most Polluted : {df.iloc[0]['City']} (AQI: {df.iloc[0]['AQI']})")
    print(f"Cleanest City : {df.iloc[-1]['City']} (AQI: {df.iloc[-1]['AQI']})")
    print(f"Average AQI   : {df['AQI'].mean():.1f}")
    print(f"Highest AQI   : {df['AQI'].max()}")
    print(f"Lowest AQI    : {df['AQI'].min()}")
    print("\n=== FULL TABLE ===")
    print(df.to_string(index=False))

    # Save enriched data
    df.to_csv("data/aqi_analyzed.csv", index=False)
    print("\nSaved to data/aqi_analyzed.csv!")
    return df

if __name__ == "__main__":
    load_and_analyze()