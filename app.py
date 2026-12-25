import sqlite3
from flask import render_template, Flask, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'techteam-parsley'
#opening databate
def get_db_connection():
    conn = sqlite3.connect('SQL/TechTeam.db')
    conn.row_factory = sqlite3.Row
    return conn

# route that runs when you visit http://127.0.0.
# then a /add thing
# - - - - - - - - - - - - - - - - - #
# - - - - - - - - - - - - - - - - - #
@app.route('/add', methods=['GET', 'POST'])

def add_equipment():
    if request.method == 'POST':
        name = request.form['equipment_name'].strip()
        category = request.form['category'].strip()
        quantity = request.form['quantity']
        storage_location = request.form['storage_location'].strip()

        if not name or not category or not quantity or not storage_location:
            flash('All fields are required.', 'error')
            return render_template('add.html')
        #errors hehe
        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            flash('Quantity must be a positive integer.', 'error')
            return render_template('add.html')

        conn = get_db_connection()
        conn.execute('INSERT INTO equipment (equipment_name, category, quantity, storage_location) VALUES (?, ?, ?, ?)',
                     (name, category, quantity, storage_location))
        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    #conn = get_db_connection()
    return render_template('add.html')
 # - - - - - - - - - - - - - - - - - #
 # - - - - - - - - - - - - - - - - - #

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_equipment(id):
    conn = get_db_connection()

    if request.method == 'POST':
        equipment_name = request.form['equipment_name'].strip()
        category = request.form['category'].strip()
        quantity = request.form['quantity']
        storage_location = request.form['storage_location'].strip()
        
        equipment = conn.execute('SELECT * FROM equipment WHERE equipment_ID = ?', (id,)).fetchone()

        if not equipment_name or not category or not quantity or not storage_location:
            flash('All fields are required.', 'error')
            conn.close()
            return render_template('edit.html', equipment=equipment)

        try:
            quantity = int(quantity)
            if quantity <= 0:
                raise ValueError
        except ValueError:
            flash('Quantity must be a positive integer.', 'error')
            conn.close()
            return render_template('edit.html', equipment=equipment)

        # updating using WHERE equipment_id = something?
        conn.execute('UPDATE equipment SET equipment_name = ?, category = ?, quantity = ?, storage_location = ? WHERE equipment_ID = ?', (equipment_name, category, quantity, storage_location, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    item = conn.execute('SELECT * FROM equipment WHERE equipment_ID = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit.html', equipment=item)


@app.route('/')
def index():
    search_query = request.args.get('q', '').strip()
    selected_category = request.args.get('category', '').strip()

    conn = get_db_connection()
    categories = conn.execute('SELECT DISTINCT category FROM equipment').fetchall()
    # building sql query
    sql = 'SELECT * FROM equipment WHERE 1=1'
    params = []

    if search_query:
        sql += ' AND equipment_name LIKE ?'
        params.append(f'%{search_query}%')
    if selected_category:
        sql += ' AND category = ?'
        params.append(selected_category)

    stuff = conn.execute(sql, params).fetchall()
    conn.close()
    return render_template('index.html', equipment=stuff, categories=categories, search_query=search_query, selected_category=selected_category)

"""
def index():
    conn = get_db_connection()
    stuff = conn.execute('SELECT * FROM equipment').fetchall()
    conn.close()
    return render_template('index.html', equipment=stuff)
"""