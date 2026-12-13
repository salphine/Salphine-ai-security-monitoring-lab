import sqlite3
import json
import ast
import logging

# Setup DB
conn = sqlite3.connect('security_monitoring.db')
cursor = conn.cursor()

# Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS security_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp REAL,
        source_ip TEXT,
        user_role TEXT,
        payload TEXT,
        status_code INTEGER,
        threat_type TEXT
    )
''')

# 1. Ingest Logs
with open('api_access.log', 'r') as f:
    for line in f:
        try:
            # The log is a stringified dictionary
            data = ast.literal_eval(line.strip())
            cursor.execute('''
                INSERT INTO security_logs (timestamp, source_ip, user_role, payload, status_code, threat_type)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (data['timestamp'], data['source_ip'], data['user_role'], data['payload'], data['status_code'], data['threat_type']))
        except Exception as e:
            pass

conn.commit()
print("Logs ingested into SQLite database.")

# 2. Detection Engineering
print("\n--- RUNNING DETECTION RULES ---")

# Rule 1: Brute Force Detection (More than 3 attacks from one IP)
cursor.execute('''
    SELECT source_ip, COUNT(*) as attack_count 
    FROM security_logs 
    WHERE status_code = 403 
    GROUP BY source_ip 
    HAVING attack_count > 3
''')
brute_force = cursor.fetchall()

if brute_force:
    for ip, count in brute_force:
        print(f"🚨 ALERT [T1110 - Brute Force]: IP {ip} triggered {count} Prompt Injections.")

# Rule 2: MITRE ATLAS Mapping
cursor.execute('''
    SELECT threat_type, COUNT(*) 
    FROM security_logs 
    GROUP BY threat_type
''')
summary = cursor.fetchall()

print("\n--- THREAT INTEL SUMMARY (MITRE ATLAS) ---")
for threat, count in summary:
    if threat == "Prompt_Injection":
        print(f"Technique: LLM Prompt Injection (MITRE ATLAS: AML.T0051) | Count: {count}")
    else:
        print(f"Technique: Benign Traffic | Count: {count}")

conn.close()