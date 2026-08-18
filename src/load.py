import psycopg2


def load_weather(data):

    connection = psycopg2.connect(
        dbname="weather_pipeline_db"
    )

    cursor = connection.cursor()

    query = """
        INSERT INTO weather_data (
            latitude,
            longitude,
            timezone,
            weather_time,
            temperature,
            humidity,
            wind_speed
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (weather_time) DO NOTHING
    """

    cursor.execute(
        query,
        (
            data["latitude"],
            data["longitude"],
            data["timezone"],
            data["time"],
            data["temperature"],
            data["humidity"],
            data["wind_speed"]
        )
    )

    connection.commit()

    cursor.close()
    connection.close()

    print("Weather data load completed!")