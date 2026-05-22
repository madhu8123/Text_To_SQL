#!/bin/bash

echo "🔍 Text-to-SQL Generator - Setup Script"
echo "========================================"
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $python_version detected"
echo ""

# Create virtual environment (optional)
read -p "Do you want to create a virtual environment? (y/n): " create_venv

if [ "$create_venv" = "y" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✓ Virtual environment created"
    echo ""
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    echo "✓ Virtual environment activated"
    echo ""
fi

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create database
echo "Setting up sample database..."
python3 -c "
import sqlite3
import os

db_path = 'sample_database.db'

if os.path.exists(db_path):
    print('✓ Database already exists')
else:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT NOT NULL,
        email TEXT,
        city TEXT,
        country TEXT,
        registration_date DATE
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL,
        stock_quantity INTEGER
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date DATE,
        total_amount REAL,
        status TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )
    ''')
    
    conn.commit()
    conn.close()
    print('✓ Database created successfully')
"
echo ""

echo "========================================"
echo "✅ Setup completed successfully!"
echo ""
echo "To run the application:"
echo ""
echo "  Basic version:"
echo "    streamlit run app.py"
echo ""
echo "  Advanced version:"
echo "    streamlit run app_advanced.py"
echo ""

if [ "$create_venv" = "y" ]; then
    echo "Note: Make sure to activate the virtual environment first:"
    echo "    source venv/bin/activate"
    echo ""
fi

echo "========================================"
