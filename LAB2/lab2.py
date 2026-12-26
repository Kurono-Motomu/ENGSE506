import matplotlib.pyplot as plt

hours = ['08:00', '09:00', '10:00', '11:00', '12:00', '13:00', '14:00', '15:00']
temperatures = [148.5, 151.2, 153.0, 155.8, 154.2, 159.6, 158.0, 152.4] # °C (ค่ามาตรฐาน 150-160 °C)

lines = ['Line A', 'Line B', 'Line C', 'Line D']
output_units = [1250, 980, 1420, 1100] # ชิ้น

downtime_reasons = ['Material Shortage', 'Mechanical Jam', 'Sensor Error', 'Changeover',
'Power Fluctuation']
downtime_minutes = [95, 140, 45, 110, 30] # นาที

def generate_production_dashboard(hours, temps, lines, outputs, dt_reasons, dt_mins):
    # สร้าง Canvas สําหรับ 3 กราฟ
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # ----------------------------------------------------
    # Subplot 1: Line Chart (axes[0])
    # TODO: พล็อต Line chart อุณหภูมิ และเส้นควบคุมอุณหภูมิ
    axes[0].plot(hours, temps, marker='o', color='tab:blue', linewidth=2, label='Oven Temp')
    axes[0].axhline(150, color='red', linestyle='--', label='Lower Limit (150 °C)')
    axes[0].axhline(160, color='red', linestyle='--', label='Upper Limit (160 °C)')
    axes[0].set_title('Oven Temperature Trend')
    axes[0].set_xlabel('Time (Hours)')
    axes[0].set_ylabel('Temperature (°C)')
    axes[0].set_ylim(145, 165)
    axes[0].legend()
    axes[0].grid(True, linestyle=':', alpha=0.6)
    # ----------------------------------------------------
    # Subplot 2: Bar Chart (axes[1])
    # TODO: พล็อต Bar chart เปรียบเทียบผลผลิต และใส่ Data Labels
    bars = axes[1].bar(lines, outputs, color=['#4c72b0', '#dd8452', '#55a868', '#8172b3'])
    axes[1].axhline(1100, color='red', linestyle='--', label='Target (1,100 units)')
    axes[1].bar_label(bars, padding=3)  # ใส่ตัวเลขบนหัวแท่งกราฟอัตโนมัติ
    axes[1].set_title('Output by Line')
    axes[1].set_xlabel('Production Line')
    axes[1].set_ylabel('Output (Units)')
    axes[1].set_ylim(0, 1600)
    axes[1].legend()
    # ----------------------------------------------------
    # Subplot 3: Pie Chart (axes[2])
    # TODO: คํานวณหา index ของค่าสูงสุดเพื่อสร้าง list สําหรับ explode แล้วพล็อต Pie chart
    max_idx = dt_mins.index(max(dt_mins))
    explode = [0.1 if i == max_idx else 0 for i in range(len(dt_mins))]
    axes[2].pie(dt_mins, labels=dt_reasons, autopct='%.1f%%', explode=explode, startangle=90)
    axes[2].set_title('Downtime Breakdown')

    plt.tight_layout()
    plt.show()

generate_production_dashboard(hours, temperatures, lines, output_units, downtime_reasons, downtime_minutes)