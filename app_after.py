from flask import Flask, request, render_template_string, escape
import sqlite3
import bcrypt
import os

app = Flask(__name__)

# FIX 1: Hardcoded credentials removed - now read from environment variable
ADMIN_USER = os.environ.get("ADMIN_USER")
ADMIN_PASS_HASH = os.environ.get("ADMIN_PASS_HASH")  # stored as a bcrypt hash, never plain text

# FIX 2: SQL Injection fixed using parameterized query
@app.route('/user')
def get_user():
    username = request.args.get('username')
    conn = sqlite3.connect('users.db')
    query = "SELECT * FROM users WHERE username = ?"
    result = conn.execute(query, (username,)).fetchall()
    return str(result)

# FIX 3: Cross-Site Scripting (XSS) fixed by escaping user input
@app.route('/greet')
def greet():
    name = request.args.get('name', '')
    safe_name = escape(name)
    return render_template_string(f"<h1>Hello {safe_name}</h1>")

# FIX 4: Passwords are now hashed before storing
@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    conn = sqlite3.connect('users.db')
    conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
    conn.commit()
    return "Registered"

# FIX 5: Debug mode disabled for production
if __name__ == '__main__':
    app.run(debug=False)