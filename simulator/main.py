import json

from simulator.equipment import Motor
from simulator.sensors import generate_sensor_data


def main():

    # 创建电机
    motor = Motor("MOTOR_001", "工业电机")

    # 启动电机
    motor.start()

    # 获取传感器数据
    sensor_data = generate_sensor_data()

    # 组合设备数据
    device_data = {
        "device_id": motor.device_id,
        "device_name": motor.name,
        "status": motor.get_status(),
        **sensor_data
    }

    # 保存为 JSON 文件
    with open(
        "data/equipment.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            device_data,
            file,
            ensure_ascii=False,
            indent=4
        )

    # 转换成 JSON 字符串
    result = json.dumps(
        device_data,
        ensure_ascii=False,
        indent=4
    )

    print(result)


if __name__ == "__main__":
    main()