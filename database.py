import sqlite3
import json
from datetime import datetime
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'scam_detector.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            category TEXT NOT NULL,
            score INTEGER NOT NULL,
            classification TEXT NOT NULL,
            reasons TEXT NOT NULL,
            scan_date DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_scan(message, category, score, classification, reasons):
    conn = get_db_connection()
    # Save reasons as JSON string to easily parse later
    reasons_json = json.dumps(reasons)
    conn.execute(
        'INSERT INTO scans (message, category, score, classification, reasons, scan_date) VALUES (?, ?, ?, ?, ?, ?)',
        (message, category, score, classification, reasons_json, datetime.now())
    )
    conn.commit()
    conn.close()

def get_all_scans():
    conn = get_db_connection()
    scans = conn.execute('SELECT * FROM scans ORDER BY scan_date DESC').fetchall()
    conn.close()
    
    # Convert Row objects to dicts and parse JSON reasons
    result = []
    for scan in scans:
        scan_dict = dict(scan)
        scan_dict['reasons'] = json.loads(scan_dict['reasons'])
        result.append(scan_dict)
    return result

def get_dashboard_stats():
    conn = get_db_connection()
    total_scans = conn.execute('SELECT COUNT(*) FROM scans').fetchone()[0]
    safe_scans = conn.execute('SELECT COUNT(*) FROM scans WHERE classification = "Safe"').fetchone()[0]
    suspicious_scans = conn.execute('SELECT COUNT(*) FROM scans WHERE classification = "Suspicious"').fetchone()[0]
    likely_scams = conn.execute('SELECT COUNT(*) FROM scans WHERE classification = "Likely Scam"').fetchone()[0]
    conn.close()
    
    return {
        'total': total_scans,
        'safe': safe_scans,
        'suspicious': suspicious_scans,
        'likely_scam': likely_scams
    }
