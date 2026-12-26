from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# Flaw 1: Hardcoded credentials
ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

# Flaw 2: SQL Injection
@app.route('/user')
def get_user():
    username = request.args.get('username')
    conn = sqlite3.connect('users.db')
    query = f"SELECT * FROM users WHERE username = '{username}'"
    result = conn.execute(query).fetchall()
    return str(result)

# Flaw 3: Cross-Site Scripting (XSS)
@app.route('/greet')
def greet():
    name = request.args.get('name', '')
    return render_template_string(f"<h1>Hello {name}</h1>")

# Flaw 4: No password hashing
@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')
    conn = sqlite3.connect('users.db')
    conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    return "Registered"

# Flaw 5: Debug mode enabled in production
if __name__ == '__main__':
    app.run(debug=True)