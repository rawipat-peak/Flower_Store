#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ระบบฐานข้อมูลร้านขายดอกไม้ (Flower Store Database)
สร้างตารางหลัก (Flowers) และตารางรอง (Categories) พร้อมข้อมูลตัวอย่าง
"""

import sqlite3
import os
from datetime import datetime

def create_flower_store_database(db_name='flowers_store.db'):
    """
    สร้างฐานข้อมูล SQLite พร้อมสคีมาและข้อมูลตัวอย่าง
    """
    
    # ลบฐานข้อมูลเก่าถ้ามีอยู่
    if os.path.exists(db_name):
        os.remove(db_name)
        print(f"✓ ลบฐานข้อมูลเก่า: {db_name}")
    
    # สร้างการเชื่อมต่อฐานข้อมูล
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # เปิดใช้ Foreign Key Constraints
    cursor.execute("PRAGMA foreign_keys = ON")
    
    print("\n📦 สร้างตารางฐานข้อมูล...")
    
    # ===== ตารางที่ 1: Categories (ตารางรอง) =====
    print("\n1️⃣ สร้างตาราง Categories...")
    cursor.execute('''
        CREATE TABLE Categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT NOT NULL UNIQUE,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # ===== ตารางที่ 2: Flowers (ตารางหลัก) =====
    print("2️⃣ สร้างตาราง Flowers...")
    cursor.execute('''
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
    ''')
    
    print("\n✅ สร้างตารางเสร็จสิ้น")
    
    # ===== เพิ่มข้อมูลตัวอย่าง (Mock Data) =====
    print("\n📝 เพิ่มข้อมูลตัวอย่าง...")
    
    # เพิ่มข้อมูลลงตาราง Categories
    categories_data = [
        ("โรส", "ดอกกุหลาบสีแดง สีชมพู สีขาว อสูรงาม"),
        ("ทิวลิป", "ดอกทิวลิปสีสด เบ็ดเบิ้ลอักษร"),
        ("แนวลอนดิก", "ดอกแนวลอนดิกหอมสดชื่น สีสันสวย"),
        ("ซันฟลาวเวอร์", "ดอกทานตะวันสดใจ สูงงาม"),
        ("ไลลิ่ม", "ดอกลิลลี่หอมแพรว สีตัดกันชัด"),
    ]
    
    cursor.executemany(
        'INSERT INTO Categories (category_name, description) VALUES (?, ?)',
        categories_data
    )
    
    # ดึง category IDs ที่เพิ่งสร้าง
    cursor.execute('SELECT category_id, category_name FROM Categories ORDER BY category_id')
    categories = {row[1]: row[0] for row in cursor.fetchall()}
    
    # เพิ่มข้อมูลลงตาราง Flowers
    flowers_data = [
        # โรส
        ("โรสแดงสด", categories["โรส"], 50.00, 15, "ดอกกุหลาบแดงแท้ หอมเย็น สดใจนาน", "แดง", "หอมนุ่ม"),
        ("โรสชมพูอ่อน", categories["โรส"], 45.00, 20, "ดอกกุหลาบชมพูสำหรับงานแต่งงาน", "ชมพูอ่อน", "หอมมัก"),
        
        # ทิวลิป
        ("ทิวลิปสีม่วง", categories["ทิวลิป"], 35.00, 10, "ดอกทิวลิปทรัพย์แท้ สีม่วงลึก", "ม่วง", "ปนกลิ่นหวาน"),
        
        # ซันฟลาวเวอร์
        ("ซันฟลาวเวอร์สีทอง", categories["ซันฟลาวเวอร์"], 60.00, 8, "ดอกทานตะวันสีทองจรัส ดอกใหญ่โตด", "ทอง", "กลิ่นธรรมชาติ"),
        
        # ไลลิ่ม
        ("ไลลี่สีชมพูเข้ม", categories["ไลลิ่ม"], 55.00, 12, "ดอกลิลลี่สีชมพูเข้ม หอมแรง สดนาน", "ชมพูเข้ม", "หอมแรง"),
    ]
    
    cursor.executemany(
        '''INSERT INTO Flowers 
           (flower_name, category_id, price, stock_quantity, description, color, fragrance) 
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        flowers_data
    )
    
    # บันทึกการเปลี่ยนแปลง
    conn.commit()
    
    print("✅ เพิ่มข้อมูลสำเร็จแล้ว")
    
    # ===== แสดงข้อมูลที่ถูกสร้าง =====
    print("\n" + "="*80)
    print("📊 ข้อมูลที่ถูกสร้าง")
    print("="*80)
    
    # แสดงข้อมูลจากตาราง Categories
    print("\n📌 ตาราง Categories:")
    print("-" * 80)
    cursor.execute('SELECT * FROM Categories')
    categories_rows = cursor.fetchall()
    print(f"{'ID':<5} {'ชื่อหมวดหมู่':<20} {'คำอธิบาย':<45} {'วันสร้าง':<10}")
    print("-" * 80)
    for row in categories_rows:
        category_id, category_name, description, created_at = row
        print(f"{category_id:<5} {category_name:<20} {description[:45]:<45} {created_at[:10]:<10}")
    
    # แสดงข้อมูลจากตาราง Flowers
    print("\n🌸 ตาราง Flowers:")
    print("-" * 80)
    cursor.execute('''
        SELECT f.flower_id, f.flower_name, c.category_name, f.price, 
               f.stock_quantity, f.color, f.fragrance
        FROM Flowers f
        JOIN Categories c ON f.category_id = c.category_id
    ''')
    flowers_rows = cursor.fetchall()
    print(f"{'ID':<4} {'ชื่อดอกไม้':<20} {'หมวดหมู่':<15} {'ราคา':<8} {'จำนวน':<6} {'สี':<12} {'กลิ่น':<12}")
    print("-" * 80)
    for row in flowers_rows:
        flower_id, flower_name, category_name, price, stock, color, fragrance = row
        print(f"{flower_id:<4} {flower_name:<20} {category_name:<15} {price:<8.2f} {stock:<6} {color:<12} {fragrance:<12}")
    
    # ปิดการเชื่อมต่อ
    conn.close()
    
    print("\n" + "="*80)
    print(f"✨ ฐานข้อมูล '{db_name}' ถูกสร้างเสร็จสิ้น!")
    print("="*80 + "\n")
    
    # อธิบายคอลัมน์
    print("📋 รายละเอียดคอลัมน์ของแต่ละตาราง:")
    print("\n✅ ตาราง Categories (ตารางรอง):")
    print("   • category_id (INTEGER, PRIMARY KEY): รหัสหมวดหมู่ - สร้างอัตโนมัติเพิ่มทีละ 1")
    print("   • category_name (TEXT, NOT NULL, UNIQUE): ชื่อหมวดหมู่ - ไม่ซ้ำกัน")
    print("   • description (TEXT): คำอธิบายหมวดหมู่")
    print("   • created_at (TIMESTAMP): วันเวลาที่สร้างแถว - อัตโนมัติเป็นเวลาปัจจุบัน")
    
    print("\n✅ ตาราง Flowers (ตารางหลัก):")
    print("   • flower_id (INTEGER, PRIMARY KEY): รหัสดอกไม้ - สร้างอัตโนมัติเพิ่มทีละ 1")
    print("   • flower_name (TEXT, NOT NULL): ชื่อดอกไม้ - ห้ามเว้น")
    print("   • category_id (INTEGER, NOT NULL, FOREIGN KEY): รหัสหมวดหมู่ - ลิงก์ไปยัง Categories")
    print("   • price (REAL, NOT NULL): ราคาดอกไม้ (ทศนิยมได้)")
    print("   • stock_quantity (INTEGER): จำนวนดอกไม้ในคลัง - ค่าเริ่มต้น 0")
    print("   • description (TEXT): คำอธิบายดอกไม้")
    print("   • color (TEXT): สีดอกไม้")
    print("   • fragrance (TEXT): ลักษณะของกลิ่น")
    print("   • created_at (TIMESTAMP): วันเวลาที่สร้างแถว - อัตโนมัติเป็นเวลาปัจจุบัน")
    
    print("\n🔗 ความสัมพันธ์ Foreign Key:")
    print("   Flowers.category_id → Categories.category_id")
    print("   • ON DELETE CASCADE: ลบหมวดหมู่จะลบดอกไม้ที่เกี่ยวข้องด้วย")
    print("   • ON UPDATE CASCADE: อัปเดต category_id จะอัปเดตไปยังดอกไม้ด้วย")
    

if __name__ == "__main__":
    create_flower_store_database('flowers_store.db')
