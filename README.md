# 📘 วิชา ENGSE506

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.11.2-11557C?style=for-the-badge)
![Course](https://img.shields.io/badge/Course-ENGSE506-00A86B?style=for-the-badge)

คลังเก็บโค้ดแบบฝึกหัดและการทดลองเขียนโปรแกรมด้วยภาษา Python สำหรับรายวิชา **ENGSE506** พร้อมคู่มือการตั้งค่า Virtual Environment และการติดตั้ง Library ที่จำเป็น

---

## 📂 โครงสร้างโปรเจกต์

```text
ENGSE506/
├── LAB1/
│   ├── hello.py        # พื้นฐาน print, ตัวแปร, การคำนวณ และ if/else
│   ├── loop.py         # การใช้งานลูป for, while และ list
│   ├── function.py     # การสร้างและเรียกใช้ฟังก์ชัน
│   ├── bank.py         # โปรแกรมคำนวณการแลกธนบัตรและเหรียญ
│   ├── lab1_1.py       # ฟังก์ชันตรวจจับอุณหภูมิเกินเกณฑ์ (monitor_temperatures)
│   └── lab1_2.py       # ฟังก์ชันคำนวณค่าเฉลี่ยเคลื่อนที่ของสัญญาณ (smooth_signal)
├── .gitignore          # ละเว้นโฟลเดอร์ env/ ไม่ให้ถูก track บน Git
└── README.md           # เอกสารแนะนำการใช้งานโปรเจกต์
```

> [!NOTE]
> โฟลเดอร์ `env/` ถูกระบุไว้ใน [.gitignore](.gitignore) เพื่อไม่ให้อัปโหลดสภาพแวดล้อมจำลองขึ้น GitHub เมื่อโคลนโปรเจกต์ใหม่จึงควรสร้าง Virtual Environment ตามขั้นตอนด้านล่าง

---

## 🛠️ การตั้งค่า Virtual Environment (`env`)

โปรเจกต์นี้ใช้งาน **Python 3.11** ผ่าน Virtual Environment ชื่อ `env`

### 1. สร้าง Virtual Environment (กรณีเพิ่งโคลนโปรเจกต์)

หากยังไม่มีโฟลเดอร์ `env/` ในเครื่อง ให้สร้างขึ้นมาก่อนด้วยคำสั่ง:

- **Windows**

  ```cmd
  python -m venv env
  ```

- **macOS / Linux**

  ```bash
  python3 -m venv env
  ```

### 2. เปิดใช้งาน (Activate)

| ระบบปฏิบัติการ / Shell | คำสั่ง |
| :--- | :--- |
| **Windows (Command Prompt)** | `env\Scripts\activate` |
| **Windows (PowerShell)** | `.\env\Scripts\Activate.ps1` |
| **macOS / Linux** | `source env/bin/activate` |

เมื่อเปิดใช้งานสำเร็จ จะเห็น `(env)` แสดงอยู่ด้านหน้า Prompt ใน Terminal เช่น:

```text
(env) motomu@Motomu:~/home/...
```

### 3. ปิดการใช้งาน (Deactivate)

เมื่อใช้งานเสร็จแล้ว สามารถออกจาก Virtual Environment ได้ด้วยคำสั่ง:

```bash
deactivate
```

---

## 📦 การจัดการ `pip` และ Library ที่ใช้งาน

> [!TIP]
> ควร **Activate `env`** ให้เรียบร้อยก่อนรันคำสั่ง `pip` เพื่อไม่ให้ติดตั้งแพ็กเกจปะปนกับ Python หลักของระบบ

### อัปเดต `pip` ให้เป็นเวอร์ชันล่าสุด

```bash
python -m pip install --upgrade pip
```

### ติดตั้งและตรวจสอบ Library ที่ใช้งาน

- **ติดตั้ง Library หลัก (`matplotlib`)** (สำหรับ Python ที่ใช้งานอยู่ทั่วไป ไม่ได้เจาะจงเวอร์ชัน)

  ```bash
  pip install matplotlib
  # หรือใช้ pip3 สำหรับ Python 3
  pip3 install matplotlib
  ```

- **ตรวจสอบ Package และ Version ทั้งหมดที่ติดตั้งไว้**

  ```bash
  pip list
  ```

### ติดตั้งแบบเจาะจงเวอร์ชัน Python (เช่น Python 3.11)

ใช้เมื่อในเครื่องมี Python หลายเวอร์ชัน และต้องการระบุให้ติดตั้งลงในเวอร์ชันที่ต้องการโดยตรง:

```bash
# macOS / Linux
python3.11 -m pip install matplotlib

# Windows
py -3.11 -m pip install matplotlib
```

---

## ▶️ การรันไฟล์ Python

เมื่ออยู่ใน Virtual Environment แล้ว สามารถรันไฟล์ที่ต้องการด้วยคำสั่ง:

```bash
python ชื่อไฟล์.py
```

ตัวอย่างการรันไฟล์จากโฟลเดอร์หลักของโปรเจกต์:

```bash
python LAB1/hello.py
python LAB1/lab1_1.py
```

---

## 🧪 รายการแบบฝึกหัด (Labs)

### LAB 1: พื้นฐานภาษา Python และการเขียนฟังก์ชัน

| ไฟล์ | หัวข้อ / รายละเอียด | คำสั่งรัน |
| :--- | :--- | :--- |
| [hello.py](LAB1/hello.py) | แสดงผล `Hello World!`, คำนวณตัวแปร และเงื่อนไข `if/else` | `python LAB1/hello.py` |
| [loop.py](LAB1/loop.py) | การวนซ้ำด้วย `for` (`range`), `while` และ `list` | `python LAB1/loop.py` |
| [function.py](LAB1/function.py) | การสร้างและเรียกใช้ฟังก์ชัน `say_hello` และ `add_number` | `python LAB1/function.py` |
| [bank.py](LAB1/bank.py) | คำนวณการแลกธนบัตรและเหรียญ (`1000` ถึง `1` บาท) | `python LAB1/bank.py` |
| [lab1_1.py](LAB1/lab1_1.py) | `monitor_temperatures` — หา index ที่อุณหภูมิสูงกว่าค่า `threshold` | `python LAB1/lab1_1.py` |
| [lab1_2.py](LAB1/lab1_2.py) | `smooth_signal` — หาค่าเฉลี่ยเคลื่อนที่ (`window_size=3`) ปัดทศนิยม 2 ตำแหน่ง | `python LAB1/lab1_2.py` |
