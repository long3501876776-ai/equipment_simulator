import json

device = {
    "device_name": "工业电机",
    "temperature": 42.5,
    "speed": 1450,
    "status": "running"
}

result = json.dumps(device, ensure_ascii=False, indent=4)

print(result)

import json

data = '{"temperature": 42.5, "speed": 1450}'

result = json.loads(data)

print(result["temperature"])
print(result["speed"])