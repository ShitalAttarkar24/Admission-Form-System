from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("admission.db")
    return conn

# Create table
conn = get_db()
conn.execute('''
CREATE TABLE IF NOT EXISTS admission (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    father TEXT,
    mother TEXT,
    dob TEXT,
    gender TEXT,
    mobile TEXT,
    email TEXT,
    address TEXT,
    percentage TEXT,
    year TEXT,
    board TEXT,
    course TEXT,
    subject TEXT
)
''')
conn.close()

@app.route('/')
def form():
    return render_template("form.html")

@app.route('/submit', methods=['POST'])
def submit():
    data = (
        request.form['name'],
        request.form['father'],
        request.form['mother'],
        request.form['dob'],
        request.form['gender'],
        request.form['mobile'],
        request.form['email'],
        request.form['address'],
        request.form['percentage'],
        request.form['year'],
        request.form['board'],
        request.form['course'],
        request.form['subject']
    )

    conn = get_db()
    conn.execute('''
        INSERT INTO admission 
        (name, father, mother, dob, gender, mobile, email, address, percentage, year, board, course, subject)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', data)
    conn.commit()
    conn.close()

    return render_template("success.html", name=request.form['name'])

if __name__ == "__main__":
    app.run(debug=True,port=50000)