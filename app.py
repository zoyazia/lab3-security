from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    # SQL Injection risk
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    cursor.execute(query)
    user = cursor.fetchone()

    # No validation + plain text password
    if user:
        return "Login successful"
    else:
        return "Login failed"

app.run(debug=True)  # Debug mode enabled
