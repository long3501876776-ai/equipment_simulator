class Motor:

    def __init__(self, name, speed):
        self.name = name
        self.speed = speed

    def show_info(self):
        print("设备名称：", self.name)
        print("设备转速：", self.speed)


motor1 = Motor("工业电机", 1450)

motor1.show_info()

def start(self):
    print("电机启动")

def stop(self):
    print("电机停止")

motor1.start()
motor1.stop()