import logging

from extract import extract_weather
from transform import transform_weather
from load import load_weather


logging.basicConfig(
    filename="logs/weather_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    print("Starting weather ETL pipeline...")
    logging.info("Weather ETL pipeline started")

    try:

        raw_data = extract_weather()

        weather_data = transform_weather(raw_data)

        load_weather(weather_data)

        logging.info(
            "Weather ETL pipeline completed successfully"
        )

        print(
            "Weather ETL pipeline completed successfully!"
        )

    except Exception as error:

        logging.error(
            "Weather ETL pipeline failed: %s",
            error
        )

        print("Weather ETL pipeline failed.")
        print(error)


if __name__ == "__main__":
    main()