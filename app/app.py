from flask import Flask, render_template, request, jsonify
import sqlite3
import json
import subprocess
import tempfile
import os
import logging
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Database setup
def init_db():
    conn = sqlite3.connect('text_editor.db')
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/save', methods=['POST'])
def save_document():
    data = request.json
    filename = data.get('filename', 'untitled.txt')
    content = data.get('content', '')
    
    conn = sqlite3.connect('text_editor.db')
    c = conn.cursor()
    c.execute('''
        INSERT OR REPLACE INTO documents (filename, content, updated_at)
        VALUES (?, ?, ?)
    ''', (filename, content, datetime.now()))
    conn.commit()
    conn.close()
    
    return jsonify({'status': 'success'})

@app.route('/api/check-syntax', methods=['POST'])
def check_syntax():
    data = request.json
    code = data.get('code', '')
    language = data.get('language', 'python')
    
    try:
        if language == 'python':
            # Create temporary file to check Python syntax
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            # Check Python syntax
            result = subprocess.run(['python3', '-m', 'py_compile', temp_file], 
                                 capture_output=True, text=True)
            os.unlink(temp_file)
            
            if result.returncode == 0:
                return jsonify({'valid': True, 'message': 'Syntax is valid'})
            else:
                return jsonify({'valid': False, 'message': result.stderr})
                
        elif language == 'javascript':
            # For JavaScript, we'll use a simple node.js syntax check
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
                f.write(code)
                temp_file = f.name
            
            result = subprocess.run(['node', '--check', temp_file], 
                                 capture_output=True, text=True)
            os.unlink(temp_file)
            
            if result.returncode == 0:
                return jsonify({'valid': True, 'message': 'Syntax is valid'})
            else:
                return jsonify({'valid': False, 'message': result.stderr})
                
    except Exception as e:
        return jsonify({'valid': False, 'message': str(e)})
    
    return jsonify({'valid': True, 'message': 'Language not supported for syntax checking'})

@app.route('/api/ai-suggest', methods=['POST'])
def ai_suggest():
    data = request.json
    code = data.get('code', '')
    context = data.get('context', '')
    
    # Basic AI suggestion - you can integrate with OpenAI API or local ML model
    suggestions = [
        "Consider adding error handling",
        "This function might benefit from documentation",
        "You could optimize this loop",
        "Consider using list comprehension for better performance"
    ]
    
    return jsonify({'suggestions': suggestions})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
