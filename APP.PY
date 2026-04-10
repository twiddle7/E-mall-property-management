from flask import Flask, render_template, request, redirect
import mysql.connector

# ✅ CREATE APP FIRST (VERY IMPORTANT)
app = Flask(__name__)

# ✅ DATABASE CONNECTION
def db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="devi@111111",
        database="emall_db"
    )

# ---------------- DASHBOARD ---------------- #
@app.route('/')
def dashboard():
    conn = db()
    cursor = conn.cursor()

    # counts
    cursor.execute("SELECT COUNT(*) FROM property")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM property WHERE status='Available'")
    available = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM property WHERE status='Occupied'")
    occupied = cursor.fetchone()[0]

    # ✅ RECENT PROPERTIES
    cursor.execute("SELECT * FROM property ORDER BY property_id DESC LIMIT 5")
    properties = cursor.fetchall()

    return render_template(
        'dashboard.html',
        total=total,
        available=available,
        occupied=occupied,
        properties=properties
    )

# ---------------- PROPERTY ---------------- #
@app.route('/property')
def property_page():
    conn = db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM property")
    data = cursor.fetchall()

    return render_template('property.html', properties=data)

@app.route('/add_property', methods=['POST'])
def add_property():
    type = request.form['type']
    size = request.form['size']
    rent = request.form['rent']

    conn = db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO property(type,size,rent_amount,status) VALUES (%s,%s,%s,'Available')",
        (type, size, rent)
    )
    conn.commit()

    return redirect('/property')

@app.route('/delete_property/<int:id>')
def delete_property(id):
    conn = db()
    cursor = conn.cursor()

    cursor.execute("SELECT status FROM property WHERE property_id=%s", (id,))
    status = cursor.fetchone()

    if status and status[0] == 'Occupied':
        return "❌ Cannot delete occupied property!"

    cursor.execute("DELETE FROM property WHERE property_id=%s", (id,))
    conn.commit()

    return redirect('/property')

# ---------------- TENANT ---------------- #
@app.route('/tenant')
def tenant_page():
    conn = db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT t.tenant_id, t.name, l.property_id, l.rent
        FROM tenant t
        LEFT JOIN lease l ON t.tenant_id = l.tenant_id
    """)
    tenants = cursor.fetchall()

    cursor.execute("SELECT * FROM property WHERE status='Available'")
    properties = cursor.fetchall()

    return render_template('tenant.html', tenants=tenants, properties=properties)

@app.route('/add_tenant', methods=['POST'])
def add_tenant():
    name = request.form['name']
    property_id = request.form['property_id']
    rent = request.form['rent']

    conn = db()
    cursor = conn.cursor()

    # insert tenant
    cursor.execute("INSERT INTO tenant(name) VALUES (%s)", (name,))
    tenant_id = cursor.lastrowid

    # insert lease
    cursor.execute(
        "INSERT INTO lease(property_id, tenant_id, rent) VALUES (%s,%s,%s)",
        (property_id, tenant_id, rent)
    )

    conn.commit()

    return redirect('/tenant')

# ---------------- RUN ---------------- #
if __name__ == '__main__':
    app.run(debug=True)
