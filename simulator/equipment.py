class Motor:

    def __init__(self, device_id, name):
        self.device_id = device_id
        self.name = name
        self.status = "stopped"

    def start(self):
        self.status = "running"

    def stop(self):
        self.status = "stopped"

    def get_status(self):
        return self.status