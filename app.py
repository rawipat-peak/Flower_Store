import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, 'flowers_store.db')

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            category_id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT NOT NULL UNIQUE,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    c.execute('''
        CREATE TABLE IF NOT EXISTS flowers (
            flower_id INTEGER PRIMARY KEY AUTOINCREMENT,
            flower_name TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            price REAL NOT NULL,
            stock_quantity INTEGER DEFAULT 0,
            description TEXT,
            color TEXT,
            fragrance TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (category_id) REFERENCES categories(category_id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    conn = get_db_connection()
    flowers = conn.execute('''
        SELECT f.*, c.category_name 
        FROM flowers f
        LEFT JOIN categories c ON f.category_id = c.category_id
        ORDER BY f.flower_id DESC
    ''').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers, page='home')

@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories ORDER BY category_id DESC').fetchall()
    conn.close()
    return render_template('index.html', categories=categories, page='categories')

@app.route('/categories/add', methods=['GET'])
def add_category_form():
    return render_template('index.html', page='add_category')

@app.route('/categories/create', methods=['POST'])
def create_category():
    category_name = request.form.get('category_name', '').strip()
    description = request.form.get('description', '').strip()
    
    if not category_name:
        flash('กรุณากรอกชื่อหมวดหมู่', 'error')
        return redirect(url_for('add_category_form'))
    
    try:
        conn = get_db_connection()
        conn.execute(
            'INSERT INTO categories (category_name, description) VALUES (?, ?)',
            (category_name, description)
        )
        conn.commit()
        conn.close()
        flash(f'เพิ่มหมวดหมู่ "{category_name}" สำเร็จ', 'success')
    except sqlite3.IntegrityError:
        flash('หมวดหมู่นี้มีอยู่แล้ว', 'error')
    
    return redirect(url_for('categories'))

@app.route('/categories/<int:category_id>/edit', methods=['GET'])
def edit_category_form(category_id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM categories WHERE category_id = ?', (category_id,)).fetchone()
    conn.close()
    
    if not category:
        flash('ไม่พบหมวดหมู่ที่ต้องการแก้ไข', 'error')
        return redirect(url_for('categories'))
    
    return render_template('index.html', category=category, page='edit_category')

@app.route('/categories/<int:category_id>/update', methods=['POST'])
def update_category(category_id):
    category_name = request.form.get('category_name', '').strip()
    description = request.form.get('description', '').strip()
    
    if not category_name:
        flash('กรุณากรอกชื่อหมวดหมู่', 'error')
        return redirect(url_for('edit_category_form', category_id=category_id))
    
    try:
        conn = get_db_connection()
        conn.execute(
            'UPDATE categories SET category_name = ?, description = ? WHERE category_id = ?',
            (category_name, description, category_id)
        )
        conn.commit()
        conn.close()
        flash(f'อัปเดตหมวดหมู่ "{category_name}" สำเร็จ', 'success')
    except sqlite3.IntegrityError:
        flash('หมวดหมู่นี้มีอยู่แล้ว', 'error')
    
    return redirect(url_for('categories'))

@app.route('/categories/<int:category_id>/delete', methods=['POST'])
def delete_category(category_id):
    conn = get_db_connection()
    category = conn.execute('SELECT * FROM categories WHERE category_id = ?', (category_id,)).fetchone()
    
    if category:
        conn.execute('DELETE FROM categories WHERE category_id = ?', (category_id,))
        conn.commit()
        flash(f'ลบหมวดหมู่ "{category["category_name"]}" สำเร็จ', 'success')
    else:
        flash('ไม่พบหมวดหมู่ที่ต้องการลบ', 'error')
    
    conn.close()
    return redirect(url_for('categories'))

@app.route('/flowers')
def flowers():
    conn = get_db_connection()
    flowers = conn.execute('''
        SELECT f.*, c.category_name 
        FROM flowers f
        LEFT JOIN categories c ON f.category_id = c.category_id
        ORDER BY f.flower_id DESC
    ''').fetchall()
    conn.close()
    return render_template('index.html', flowers=flowers, page='flowers')

@app.route('/flowers/add', methods=['GET'])
def add_flower_form():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories ORDER BY category_id').fetchall()
    conn.close()
    return render_template('index.html', categories=categories, page='add_flower')

@app.route('/flowers/create', methods=['POST'])
def create_flower():
    flower_name = request.form.get('flower_name', '').strip()
    category_id = request.form.get('category_id', '')
    price = request.form.get('price', '')
    stock_quantity = request.form.get('stock_quantity', '0')
    description = request.form.get('description', '').strip()
    color = request.form.get('color', '').strip()
    fragrance = request.form.get('fragrance', '').strip()
    
    errors = []
    if not flower_name:
        errors.append('กรุณากรอกชื่อดอกไม้')
    if not category_id:
        errors.append('กรุณาเลือกหมวดหมู่')
    try:
        price = float(price) if price else 0
        if price < 0:
            errors.append('ราคาต้องเป็นจำนวนบวก')
    except ValueError:
        errors.append('ราคาต้องเป็นตัวเลข')
    
    try:
        stock_quantity = int(stock_quantity) if stock_quantity else 0
        if stock_quantity < 0:
            errors.append('จำนวนสต็อกต้องเป็นจำนวนบวก')
    except ValueError:
        errors.append('จำนวนสต็อกต้องเป็นตัวเลข')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('add_flower_form'))
    
    try:
        conn = get_db_connection()
        conn.execute(
            '''INSERT INTO flowers 
               (flower_name, category_id, price, stock_quantity, description, color, fragrance)
               VALUES (?, ?, ?, ?, ?, ?, ?)''',
            (flower_name, category_id, price, stock_quantity, description, color, fragrance)
        )
        conn.commit()
        conn.close()
        flash(f'เพิ่มดอกไม้ "{flower_name}" สำเร็จ', 'success')
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}', 'error')
    
    return redirect(url_for('flowers'))

@app.route('/flowers/<int:flower_id>/edit', methods=['GET'])
def edit_flower_form(flower_id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM flowers WHERE flower_id = ?', (flower_id,)).fetchone()
    categories = conn.execute('SELECT * FROM categories ORDER BY category_id').fetchall()
    conn.close()
    
    if not flower:
        flash('ไม่พบดอกไม้ที่ต้องการแก้ไข', 'error')
        return redirect(url_for('flowers'))
    
    return render_template('index.html', flower=flower, categories=categories, page='edit_flower')

@app.route('/flowers/<int:flower_id>/update', methods=['POST'])
def update_flower(flower_id):
    flower_name = request.form.get('flower_name', '').strip()
    category_id = request.form.get('category_id', '')
    price = request.form.get('price', '')
    stock_quantity = request.form.get('stock_quantity', '0')
    description = request.form.get('description', '').strip()
    color = request.form.get('color', '').strip()
    fragrance = request.form.get('fragrance', '').strip()
    
    errors = []
    if not flower_name:
        errors.append('กรุณากรอกชื่อดอกไม้')
    if not category_id:
        errors.append('กรุณาเลือกหมวดหมู่')
    try:
        price = float(price) if price else 0
        if price < 0:
            errors.append('ราคาต้องเป็นจำนวนบวก')
    except ValueError:
        errors.append('ราคาต้องเป็นตัวเลข')
    
    try:
        stock_quantity = int(stock_quantity) if stock_quantity else 0
        if stock_quantity < 0:
            errors.append('จำนวนสต็อกต้องเป็นจำนวนบวก')
    except ValueError:
        errors.append('จำนวนสต็อกต้องเป็นตัวเลข')
    
    if errors:
        for error in errors:
            flash(error, 'error')
        return redirect(url_for('edit_flower_form', flower_id=flower_id))
    
    try:
        conn = get_db_connection()
        conn.execute(
            '''UPDATE flowers 
               SET flower_name = ?, category_id = ?, price = ?, stock_quantity = ?, 
                   description = ?, color = ?, fragrance = ?
               WHERE flower_id = ?''',
            (flower_name, category_id, price, stock_quantity, description, color, fragrance, flower_id)
        )
        conn.commit()
        conn.close()
        flash(f'อัปเดตดอกไม้ "{flower_name}" สำเร็จ', 'success')
    except Exception as e:
        flash(f'เกิดข้อผิดพลาด: {str(e)}', 'error')
    
    return redirect(url_for('flowers'))

@app.route('/flowers/<int:flower_id>/delete', methods=['POST'])
def delete_flower(flower_id):
    conn = get_db_connection()
    flower = conn.execute('SELECT * FROM flowers WHERE flower_id = ?', (flower_id,)).fetchone()
    
    if flower:
        conn.execute('DELETE FROM flowers WHERE flower_id = ?', (flower_id,))
        conn.commit()
        flash(f'ลบดอกไม้ "{flower["flower_name"]}" สำเร็จ', 'success')
    else:
        flash('ไม่พบดอกไม้ที่ต้องการลบ', 'error')
    
    conn.close()
    return redirect(url_for('flowers'))

if __name__ == '__main__':
    app.run(debug=True)
