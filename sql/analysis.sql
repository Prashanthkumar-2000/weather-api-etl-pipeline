-- View all weather records
SELECT *
FROM weather_data
ORDER BY weather_time;


-- Total number of weather observations
SELECT COUNT(*) AS total_records
FROM weather_data;


-- Average temperature
SELECT AVG(temperature) AS average_temperature
FROM weather_data;


-- Highest temperature
SELECT MAX(temperature) AS highest_temperature
FROM weather_data;


-- Lowest temperature
SELECT MIN(temperature) AS lowest_temperature
FROM weather_data;


-- Average humidity
SELECT AVG(humidity) AS average_humidity
FROM weather_data;


-- Average wind speed
SELECT AVG(wind_speed) AS average_wind_speed
FROM weather_data;