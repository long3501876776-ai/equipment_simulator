device_name = "工业电机"
temperature = 42.5
speed = 1450
is_running = True

print(device_name)
print(temperature)
print(speed)
print(is_running)
temperature = 85

if temperature > 80:
    print("警告：电机温度过高")
else:
    print("电机温度正常")


for i in range(5):
    print("正在读取传感器数据", i + 1)