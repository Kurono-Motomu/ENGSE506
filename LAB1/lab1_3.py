def max_downtime_streak(machine_logs):
    current_streak = 0  # นับจำนวน 0 ที่ติดกันในรอบปัจจุบัน
    max_streak = 0      # เก็บจำนวน 0 ที่ติดกันมากที่สุดที่เคยเจอ

    for log in machine_logs:
        if log == 0:
            current_streak += 1
            if current_streak > max_streak:
                max_streak = current_streak
        else:
            current_streak = 0
    return max_streak

machine_logs = [1, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1]
result = max_downtime_streak(machine_logs)
print("Output:", result)