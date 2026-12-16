import random


def generate_sensor_data():

    temperature = round(random.uniform(35, 60), 2)

    speed = random.randint(1300, 1500)

    vibration = round(random.uniform(0.1, 0.8), 2)

    return {
        "temperature": temperature,
        "speed": speed,
        "vibration": vibration
    }