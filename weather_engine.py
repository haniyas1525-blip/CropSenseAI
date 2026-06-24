def get_weather(area):

    weather_data = {

        "Hyderabad": {
            "temperature": 34,
            "humidity": 52,
            "rainfall": 10
        },

        "Warangal": {
            "temperature": 31,
            "humidity": 68,
            "rainfall": 35
        },

        "Nizamabad": {
            "temperature": 29,
            "humidity": 75,
            "rainfall": 55
        }
    }

    return weather_data[area]