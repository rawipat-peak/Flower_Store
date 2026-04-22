# 🌸 Flower Store Database System

ระบบฐานข้อมูล SQLite สำหรับร้านขายดอกไม้ (Flower Store Database System)

---

## 📦 ไฟล์ที่รวมอยู่

```
Flower_Store/
├── flowers_store.db          ✅ ฐานข้อมูล SQLite (ไฟล์หลัก)
├── create_database.py         📜 สคริปต์สร้างฐานข้อมูล
├── query_database.py          🔍 เครื่องมือค้นหาและดูข้อมูล
├── DATABASE_SCHEMA.md         📋 เอกสารอธิบายโครงสร้างฐานข้อมูล
└── README.md                  📘 ไฟล์นี้
```

---

## 🗂️ โครงสร้างตาราง

### ตารางที่ 1: Categories (หมวดหมู่)
```sql
CREATE TABLE Categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

**รายละเอียดคอลัมน์:**
| คอลัมน์ | ประเภท | ข้อจำกัด | ความหมาย |
|--------|--------|---------|---------|
| category_id | INTEGER | PRIMARY KEY | รหัสประจำตัวหมวดหมู่ (อัตโนมัติ) |
| category_name | TEXT | NOT NULL, UNIQUE | ชื่อหมวดหมู่ (ไม่ซ้ำ) |
| description | TEXT | - | คำอธิบายหมวดหมู่ |
| created_at | TIMESTAMP | DEFAULT | วันเวลาสร้าง (อัตโนมัติ) |

### ตารางที่ 2: Flowers (ดอกไม้)
```sql
CREATE TABLE Flowers (
    flower_id INTEGER PRIMARY KEY AUTOINCREMENT,
    flower_name TEXT NOT NULL,
    category_id INTEGER NOT NULL,
    price REAL NOT NULL,
    stock_quantity INTEGER DEFAULT 0,
    description TEXT,
    color TEXT,
    fragrance TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES Categories(category_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
)
```

**รายละเอียดคอลัมน์:**
| คอลัมน์ | ประเภท | ข้อจำกัด | ความหมาย |
|--------|--------|---------|---------|
| flower_id | INTEGER | PRIMARY KEY | รหัสประจำตัวดอกไม้ (อัตโนมัติ) |
| flower_name | TEXT | NOT NULL | ชื่อดอกไม้ |
| category_id | INTEGER | NOT NULL, FK | รหัสหมวดหมู่ (ลิงก์ไป Categories) |
| price | REAL | NOT NULL | ราคาขาย (ทศนิยมได้) |
| stock_quantity | INTEGER | DEFAULT 0 | จำนวนในคลัง |
| description | TEXT | - | คำอธิบายดอกไม้ |
| color | TEXT | - | สีดอกไม้ |
| fragrance | TEXT | - | ลักษณะกลิ่น |
| created_at | TIMESTAMP | DEFAULT | วันเวลาสร้าง (อัตโนมัติ) |

---

## 🔗 ความสัมพันธ์ Foreign Key

```
Flowers.category_id → Categories.category_id
```

**คุณสมบัติ:**
- ✅ `ON DELETE CASCADE`: ลบหมวดหมู่ → ลบดอกไม้ทั้งหมดในหมวดนั้น
- ✅ `ON UPDATE CASCADE`: อัปเดต ID หมวด → อัปเดตในดอกไม้ด้วย

---

## 📊 ข้อมูลตัวอย่าง

### หมวดหมู่ (5 หมวด)
| ID | ชื่อ | คำอธิบาย |
|----|------|---------|
| 1 | โรส | ดอกกุหลาบสีแดง สีชมพู สีขาว อสูรงาม |
| 2 | ทิวลิป | ดอกทิวลิปสีสด เบ็ดเบิ้ลอักษร |
| 3 | แนวลอนดิก | ดอกแนวลอนดิกหอมสดชื่น สีสันสวย |
| 4 | ซันฟลาวเวอร์ | ดอกทานตะวันสดใจ สูงงาม |
| 5 | ไลลิ่ม | ดอกลิลลี่หอมแพรว สีตัดกันชัด |

### ดอกไม้ (5 รายการ)
| ID | ชื่อ | หมวดหมู่ | ราคา | จำนวน | สี | กลิ่น |
|----|------|---------|-------|-------|-----|--------|
| 1 | โรสแดงสด | โรส | 50.00 | 15 | แดง | หอมนุ่ม |
| 2 | โรสชมพูอ่อน | โรส | 45.00 | 20 | ชมพูอ่อน | หอมมัก |
| 3 | ทิวลิปสีม่วง | ทิวลิป | 35.00 | 10 | ม่วง | ปนกลิ่นหวาน |
| 4 | ซันฟลาวเวอร์สีทอง | ซันฟลาวเวอร์ | 60.00 | 8 | ทอง | กลิ่นธรรมชาติ |
| 5 | ไลลี่สีชมพูเข้ม | ไลลิ่ม | 55.00 | 12 | ชมพูเข้ม | หอมแรง |

---

## 🚀 วิธีใช้งาน

### 1️⃣ ดูเอกสารโครงสร้างฐานข้อมูล
```bash
# เปิดไฟล์ DATABASE_SCHEMA.md เพื่อดูรายละเอียดทั้งหมด
```

### 2️⃣ ใช้เครื่องมือค้นหา (Interactive Menu)
```bash
python query_database.py
```

จากนั้นเลือกตัวเลือกจากเมนู:
- `1` - แสดงดอกไม้ทั้งหมด
- `2` - แสดงหมวดหมู่ทั้งหมด
- `3` - ค้นหาดอกไม้ตามหมวดหมู่
- `4` - ดูรายละเอียดดอกไม้
- `5` - สถิติจำนวนดอกไม้
- `6` - คำนวณมูลค่าดอกไม้

### 3️⃣ ใช้ Python Script เพื่อ Query ตรง
```python
import sqlite3

conn = sqlite3.connect('flowers_store.db')
cursor = conn.cursor()

# ตัวอย่าง: ดึงดอกไม้ทั้งหมด
cursor.execute('''
    SELECT f.flower_id, f.flower_name, c.category_name, f.price 
    FROM Flowers f
    JOIN Categories c ON f.category_id = c.category_id
''')

for row in cursor.fetchall():
    print(row)

conn.close()
```

### 4️⃣ ใช้เครื่องมือ SQLite โดยตรง
```bash
# ถ้ามี SQLite Browser หรือ DB Browser for SQLite ติดตั้ง
sqlite3 flowers_store.db

# หรือใช้ SQL Query ใด ๆ
.tables
SELECT * FROM Categories;
SELECT * FROM Flowers;
```

---

## 📝 คำสั่ง SQL ที่ใช้บ่อย

### ดึงข้อมูล
```sql
-- แสดงดอกไม้ทั้งหมด พร้อมชื่อหมวดหมู่
SELECT f.*, c.category_name 
FROM Flowers f 
JOIN Categories c ON f.category_id = c.category_id;

-- ค้นหาดอกไม้ตามหมวดหมู่
SELECT * FROM Flowers WHERE category_id = 1;

-- ค้นหาดอกไม้ตามชื่อ
SELECT * FROM Flowers WHERE flower_name LIKE '%โรส%';
```

### เพิ่มข้อมูล
```sql
-- เพิ่มหมวดหมู่ใหม่
INSERT INTO Categories (category_name, description) 
VALUES ('ดอกดาวรุ่ง', 'ดอกดาวรุ่งสีสันสวย');

-- เพิ่มดอกไม้ใหม่
INSERT INTO Flowers (flower_name, category_id, price, stock_quantity, color, fragrance)
VALUES ('โรสขาว', 1, 55.00, 30, 'ขาว', 'หอมนุ่ม');
```

### อัปเดตข้อมูล
```sql
-- อัปเดตราคา
UPDATE Flowers SET price = 65.00 WHERE flower_id = 1;

-- อัปเดตจำนวนในคลัง
UPDATE Flowers SET stock_quantity = 25 WHERE flower_name = 'โรสแดงสด';
```

### ลบข้อมูล
```sql
-- ลบดอกไม้
DELETE FROM Flowers WHERE flower_id = 1;

-- ลบหมวดหมู่ (ดอกไม้จะถูกลบด้วยอัตโนมัติ)
DELETE FROM Categories WHERE category_id = 1;
```

---

## 📂 ประเภทข้อมูล

| ประเภท | ตัวอย่าง | คำอธิบาย |
|--------|---------|---------|
| INTEGER | 1, 50, 100 | จำนวนเต็มเท่านั้น |
| REAL | 50.00, 45.99 | ตัวเลขทศนิยม |
| TEXT | "โรสแดง", "หอมแรง" | ข้อความ |
| TIMESTAMP | 2026-04-22 10:30:45 | วันเวลา |

---

## 🛠️ การติดตั้ง (ถ้าต้อง)

### ต้องการใช้ query_database.py
```bash
# ติดตั้ง tabulate (สำหรับแสดงตารางสวย)
pip install tabulate
```

### ต้องการใช้ SQLite Browser
```bash
# Windows
choco install sqlitebrowser

# macOS
brew install db-browser-for-sqlite

# Linux
sudo apt-get install sqlitebrowser
```

---

## ✅ สรุมข้อมูล

- ✅ **ตาราง 2 ตาราง**: Categories และ Flowers
- ✅ **Foreign Key**: Flowers.category_id → Categories.category_id
- ✅ **ข้อมูลตัวอย่าง**: 5 หมวดหมู่ + 5 ดอกไม้
- ✅ **Constraints**: CASCADE สำหรับการลบและอัปเดต
- ✅ **เอกสารครบถ้วน**: DATABASE_SCHEMA.md อธิบายทั้งหมด
- ✅ **เครื่องมือค้นหา**: query_database.py สำหรับใช้งานง่าย

---

## 📖 ไฟล์เอกสาร

| ไฟล์ | ความหมาย | ใช้งาน |
|------|---------|--------|
| `flowers_store.db` | ฐานข้อมูล | หลัก - เก็บข้อมูล |
| `create_database.py` | สคริปต์สร้างฐานข้อมูล | รันครั้งเดียวเพื่อสร้าง |
| `query_database.py` | เครื่องมือค้นหา | ใช้ค้นหาข้อมูล |
| `DATABASE_SCHEMA.md` | เอกสารโครงสร้าง | อ่านเพื่อเข้าใจ |
| `README.md` | ไฟล์แนะนำนี้ | คู่มือการใช้งาน |

---

## 💡 เคล็ดลับและข้อแนะนำ

✅ ควรใช้ Foreign Keys เพื่อหลีกเลี่ยงข้อมูลไม่สอดคล้องกัน
✅ ให้ใส่ข้อมูลในตาราง Categories ก่อน แล้วค่อยเพิ่ม Flowers
✅ ใช้ price เป็น REAL เพื่อประมาณราคากับทศนิยม
✅ สำรองฐานข้อมูลเป็นระยะ

---

**สร้างเมื่อ**: 2026-04-22  
**ชื่อฐานข้อมูล**: flowers_store.db  
**เวอร์ชัน**: 1.0

---

## 📞 ติดต่อ

หากมีปัญหาหรือคำถาม สามารถตรวจสอบเอกสารใน DATABASE_SCHEMA.md ได้

---

🌸 **ขอบคุณที่ใช้ระบบฐานข้อมูลร้านขายดอกไม้!** 🌸
