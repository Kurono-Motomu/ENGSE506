def monitor_temperatures(temps, threshold):
    alert_indices = []
    for index, temp in enumerate(temps):
        if temp > threshold:
            alert_indices.append(index)
    return alert_indices


temps = [850, 890, 920, 880, 940, 870]
threshold = 900

result = monitor_temperatures(temps, threshold)
print("Output:", result)