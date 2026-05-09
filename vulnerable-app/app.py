from flask import Flask, request, render_template, make_response, redirect, url_for, abort
import sqlite3
import uuid
import os
import re

app = Flask(__name__)

# Database setup
DB_NAME = 'vulnerable.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, private_data TEXT)')
    c.execute("INSERT OR IGNORE INTO users (id, username, password, private_data) VALUES (1, 'admin', 'SuperSecretAdmin123!', 'Admin Vault: Launch Codes 1234')")
    c.execute("INSERT OR IGNORE INTO users (id, username, password, private_data) VALUES (2, 'john_doe', 'password123', 'Johns personal phone number: 555-0101')")
    
    c.execute('CREATE TABLE IF NOT EXISTS comments (id INTEGER PRIMARY KEY, text TEXT)')
    conn.commit()
    conn.close()

if not os.path.exists(DB_NAME):
    init_db()

# ==========================================
# ADVANCED FEATURE: Web Application Firewall (WAF)
# ==========================================
@app.before_request
def simple_waf():
    # A basic WAF that looks for common malicious patterns in the query string or form data
    malicious_patterns = [
        r'<script>',    # Basic XSS
        r'OR\s+1=1',    # Basic SQLi
        r'UNION\s+SELECT' # Basic SQLi
    ]
    
    # Check GET parameters
    for key, value in request.args.items():
        for pattern in malicious_patterns:
            if re.search(pattern, value, re.IGNORECASE):
                abort(403, "WAF Blocked Request: Malicious payload detected!")
                
    # Check POST parameters
    for key, value in request.form.items():
        for pattern in malicious_patterns:
            if re.search(pattern, value, re.IGNORECASE):
                abort(403, "WAF Blocked Request: Malicious payload detected!")

# ==========================================
# VULNERABILITY 1: Session Fixation
# ==========================================
@app.route('/')
def index():
    session_id = request.args.get('session_id') or request.cookies.get('session_id')
    if not session_id:
        session_id = str(uuid.uuid4())
    
    resp = make_response(render_template('index.html'))
    resp.set_cookie('session_id', session_id)
    return resp

# ==========================================
# VULNERABILITY 2: SQL Injection (SQLi)
# ==========================================
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        try:
            c.execute(query)
            user = c.fetchone()
            if user:
                resp = make_response(redirect(url_for('dashboard')))
                # Note: Session Fixation happens here because we don't rotate the session_id
                return resp
            else:
                error = "Invalid credentials"
        except sqlite3.Error as e:
            error = f"Database Error: {e}"
        finally:
            conn.close()
            
    return render_template('login.html', error=error)

# ==========================================
# VULNERABILITY 3: Reflected XSS
# ==========================================
@app.route('/search')
def search():
    query = request.args.get('q', '')
    return render_template('search.html', query=query)

# ==========================================
# VULNERABILITY 4: Stored XSS
# ==========================================
@app.route('/comments', methods=['GET', 'POST'])
def comments():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    if request.method == 'POST':
        new_comment = request.form.get('comment')
        if new_comment:
            c.execute("INSERT INTO comments (text) VALUES (?)", (new_comment,))
            conn.commit()
            
    c.execute("SELECT text FROM comments ORDER BY id DESC")
    all_comments = [row[0] for row in c.fetchall()]
    conn.close()
    
    return render_template('comments.html', comments=all_comments)

# ==========================================
# VULNERABILITY 5: IDOR (Insecure Direct Object Reference)
# ==========================================
@app.route('/profile')
def profile():
    # IDOR Vulnerability: 
    # It takes the 'id' from the URL and fetches the data without checking if the 
    # current logged-in user actually owns that ID.
    user_id = request.args.get('id', '1') # Defaults to 1 (Admin)
    
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT username, private_data FROM users WHERE id = ?", (user_id,))
    user_data = c.fetchone()
    conn.close()
    
    if user_data:
        username, private_data = user_data
    else:
        username, private_data = "User Not Found", "No data available."
        
    return render_template('profile.html', username=username, private_data=private_data)

@app.route('/dashboard')
def dashboard():
    session_id = request.cookies.get('session_id')
    if not session_id:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
