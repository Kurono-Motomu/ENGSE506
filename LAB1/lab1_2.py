def smooth_signal(vibrations, window_size=3):
    smoothed = []
    # วนลูปถึงแค่ตำแหน่งสุดท้ายที่ยังจับกลุ่มครบ 3 ตัวได้
    for i in range(len(vibrations) - window_size + 1):
        # ตัดลิสต์ย่อย 3 ตัวติดกัน ตั้งแต่ตำแหน่ง i ถึง i + 3
        window = vibrations[i : i + window_size]
        # หาค่าเฉลี่ยแล้วปัดทศนิยม 2 ตำแหน่ง
        avg = round(sum(window) / window_size, 2)
        smoothed.append(avg)
    return smoothed

vibrations = [10, 20, 30, 40, 50]
result = smooth_signal(vibrations)
print("Output:", result)