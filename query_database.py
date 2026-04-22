#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ยูทิลิตี้สำหรับค้นหาและดูข้อมูลจากฐานข้อมูลร้านขายดอกไม้
Utility for querying the Flower Store Database
"""

import sqlite3
from tabulate import tabulate

def connect_db(db_name='flowers_store.db'):
    """เชื่อมต่อกับฐานข้อมูล"""
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    return conn

def display_all_flowers():
    """แสดงดอกไม้ทั้งหมด"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = '''
        SELECT f.flower_id, f.flower_name, c.category_name, f.price, 
               f.stock_quantity, f.color, f.fragrance
        FROM Flowers f
        JOIN Categories c ON f.category_id = c.category_id
        ORDER BY f.flower_id
    '''
    
    cursor.execute(query)
    rows = cursor.fetchall()
    
    headers = ['ID', 'ชื่อดอกไม้', 'หมวดหมู่', 'ราคา', 'จำนวน', 'สี', 'กลิ่น']
    data = [[row[i] for i in range(7)] for row in rows]
    
    print("\n🌸 ดอกไม้ทั้งหมดในระบบ:")
    print(tabulate(data, headers=headers, tablefmt='grid'))
    
    conn.close()

def display_all_categories():
    """แสดงหมวดหมู่ทั้งหมด"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = 'SELECT category_id, category_name, description FROM Categories ORDER BY category_id'
    cursor.execute(query)
    rows = cursor.fetchall()
    
    headers = ['ID', 'หมวดหมู่', 'คำอธิบาย']
    data = [[row[i] for i in range(3)] for row in rows]
    
    print("\n📌 หมวดหมู่ดอกไม้:")
    print(tabulate(data, headers=headers, tablefmt='grid'))
    
    conn.close()

def find_flowers_by_category(category_name):
    """ค้นหาดอกไม้ตามหมวดหมู่"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = '''
        SELECT f.flower_id, f.flower_name, f.price, f.stock_quantity, 
               f.color, f.fragrance
        FROM Flowers f
        JOIN Categories c ON f.category_id = c.category_id
        WHERE c.category_name = ?
    '''
    
    cursor.execute(query, (category_name,))
    rows = cursor.fetchall()
    
    if rows:
        headers = ['ID', 'ชื่อดอกไม้', 'ราคา', 'จำนวน', 'สี', 'กลิ่น']
        data = [[row[i] for i in range(6)] for row in rows]
        print(f"\n🌸 ดอกไม้ในหมวดหมู่ '{category_name}':")
        print(tabulate(data, headers=headers, tablefmt='grid'))
    else:
        print(f"\n❌ ไม่พบหมวดหมู่ '{category_name}'")
    
    conn.close()

def get_flower_details(flower_id):
    """ดึงข้อมูลรายละเอียดดอกไม้"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = '''
        SELECT f.flower_id, f.flower_name, c.category_name, f.price,
               f.stock_quantity, f.description, f.color, f.fragrance, f.created_at
        FROM Flowers f
        JOIN Categories c ON f.category_id = c.category_id
        WHERE f.flower_id = ?
    '''
    
    cursor.execute(query, (flower_id,))
    row = cursor.fetchone()
    
    if row:
        print(f"\n📋 รายละเอียดดอกไม้ ID {flower_id}:")
        print(f"   ชื่อดอกไม้: {row['flower_name']}")
        print(f"   หมวดหมู่: {row['category_name']}")
        print(f"   ราคา: {row['price']:.2f} บาท")
        print(f"   จำนวนในคลัง: {row['stock_quantity']} ดอก")
        print(f"   สี: {row['color']}")
        print(f"   กลิ่น: {row['fragrance']}")
        print(f"   คำอธิบาย: {row['description']}")
        print(f"   วันที่สร้าง: {row['created_at']}")
    else:
        print(f"\n❌ ไม่พบดอกไม้ ID {flower_id}")
    
    conn.close()

def get_category_statistics():
    """สถิติจำนวนดอกไม้ในแต่ละหมวดหมู่"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = '''
        SELECT c.category_name, COUNT(f.flower_id) as flower_count, 
               SUM(f.stock_quantity) as total_stock
        FROM Categories c
        LEFT JOIN Flowers f ON c.category_id = f.category_id
        GROUP BY c.category_id, c.category_name
        ORDER BY c.category_id
    '''
    
    cursor.execute(query)
    rows = cursor.fetchall()
    
    headers = ['หมวดหมู่', 'จำนวนชนิด', 'จำนวนทั้งหมดในคลัง']
    data = [[row[i] for i in range(3)] for row in rows]
    
    print("\n📊 สถิติจำนวนดอกไม้ในแต่ละหมวดหมู่:")
    print(tabulate(data, headers=headers, tablefmt='grid'))
    
    conn.close()

def calculate_total_value():
    """คำนวณมูลค่าดอกไม้ทั้งหมด"""
    conn = connect_db()
    cursor = conn.cursor()
    
    query = 'SELECT SUM(price * stock_quantity) as total_value FROM Flowers'
    cursor.execute(query)
    result = cursor.fetchone()
    
    total_value = result[0] if result[0] else 0
    
    print(f"\n💰 มูลค่าดอกไม้ทั้งหมดในคลัง: {total_value:.2f} บาท")
    
    conn.close()

def main_menu():
    """เมนูหลัก"""
    while True:
        print("\n" + "="*60)
        print("🌸 ระบบค้นหาฐานข้อมูลร้านขายดอกไม้")
        print("="*60)
        print("1️⃣  แสดงดอกไม้ทั้งหมด")
        print("2️⃣  แสดงหมวดหมู่ทั้งหมด")
        print("3️⃣  ค้นหาดอกไม้ตามหมวดหมู่")
        print("4️⃣  ดูรายละเอียดดอกไม้")
        print("5️⃣  สถิติจำนวนดอกไม้")
        print("6️⃣  คำนวณมูลค่าดอกไม้")
        print("0️⃣  ออกจากโปรแกรม")
        print("="*60)
        
        choice = input("เลือกตัวเลือก (0-6): ").strip()
        
        if choice == '1':
            display_all_flowers()
        elif choice == '2':
            display_all_categories()
        elif choice == '3':
            category = input("ป้อนชื่อหมวดหมู่: ").strip()
            find_flowers_by_category(category)
        elif choice == '4':
            try:
                flower_id = int(input("ป้อน ID ของดอกไม้: ").strip())
                get_flower_details(flower_id)
            except ValueError:
                print("❌ ID ต้องเป็นตัวเลข")
        elif choice == '5':
            get_category_statistics()
        elif choice == '6':
            calculate_total_value()
        elif choice == '0':
            print("\n👋 ลาก่อน!")
            break
        else:
            print("❌ ตัวเลือกไม่ถูกต้อง")

if __name__ == "__main__":
    try:
        main_menu()
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")
