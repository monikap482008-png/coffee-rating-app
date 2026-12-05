from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('coffee.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS coffees (id INTEGER PRIMARY KEY, name TEXT, votes INTEGER)')
    coffees = [('Ethiopian Yirgacheffe', 0), ('Cold Brew', 0), ('Vanilla Latte', 0), ('Espresso', 0), ('Cappuccino', 0)]
    for name, votes in coffees:
        conn.execute('INSERT OR IGNORE INTO coffees (id, name, votes) SELECT ?, ?, ? WHERE NOT EXISTS (SELECT 1 FROM coffees WHERE name = ?)', (coffees.index((name, votes))+1, name, votes, name))
    conn.commit()
    conn.close()

@app.route('/')
def index():
    init_db()
    conn = get_db()
    coffees = conn.execute('SELECT * FROM coffees ORDER BY votes DESC').fetchall()
    conn.close()
    return render_template('index.html', coffees=coffees)

@app.route('/vote/<int:coffee_id>')
def vote(coffee_id):
    init_db()
    conn = get_db()
    conn.execute('UPDATE coffees SET votes = votes + 1 WHERE id = ?', (coffee_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
