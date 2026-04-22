import sqlite3
import json
from config import LEARNING_DB_PATH

def init_db():
    """Initialize the learning database."""
    conn = sqlite3.connect(LEARNING_DB_PATH)
    cursor = conn.cursor()
    
    # Create table for storing learned information
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS knowledge (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        topic TEXT,
        content TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    
    conn.commit()
    conn.close()

def store_knowledge(topic, content):
    """Store knowledge in the database."""
    conn = sqlite3.connect(LEARNING_DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
    INSERT INTO knowledge (topic, content) VALUES (?, ?)
    ''', (topic, content))
    
    conn.commit()
    conn.close()

def retrieve_knowledge(topic):
    """Retrieve knowledge related to a topic."""
    conn = sqlite3.connect(LEARNING_DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
    SELECT content FROM knowledge WHERE topic LIKE ? ORDER BY timestamp DESC LIMIT 5
    ''', (f'%{topic}%',))
    
    results = cursor.fetchall()
    conn.close()
    
    return [result[0] for result in results]

# Initialize the database when this module is imported
init_db()
