import mysql.connector as sql

def connect():
    global cur, conn
    conn = sql.connect(host='localhost', user='root', password='admin')
    cur = conn.cursor()

    cur.execute("CREATE database IF NOT EXISTS supermarket;")
    cur.execute("USE supermarket;")
    cur.execute("CREATE table IF NOT EXISTS cust(cust_id INT PRIMARY KEY NOT NULL,\
    cust_name VARCHAR(30),\
    gender CHAR(1),\
    age INT(3),\
    mno BIGINT NOT NULL UNIQUE,\
    city VARCHAR(20),\
    password VARCHAR(50));")
    cur.execute("""
        CREATE TABLE IF NOT EXISTS product (
        product_id INT AUTO_INCREMENT PRIMARY KEY,
        product_name VARCHAR(30),
        rate FLOAT,
        stock INT DEFAULT 0
        )""")
    cur.execute("CREATE table IF NOT EXISTS emp(emp_id INT PRIMARY KEY NOT NULL,\
        emp_name VARCHAR(30),\
        gender CHAR(1),\
        age INT(3),\
        mno BIGINT NOT NULL UNIQUE,\
        city VARCHAR(20),\
        password VARCHAR(50),\
        salary FLOAT, \
        photo MEDIUMBLOB);")

    cur.execute("CREATE TABLE IF NOT EXISTS orders (\
        order_id INT AUTO_INCREMENT PRIMARY KEY,\
        user_id INT NOT NULL,\
        order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\
        total_price DECIMAL(10, 2) NOT NULL,\
        status VARCHAR(30) DEFAULT 'Processing'\
    );")

    cur.execute("CREATE TABLE IF NOT EXISTS order_items (\
        item_id INT AUTO_INCREMENT PRIMARY KEY,\
        order_id INT NOT NULL,\
        product_id INT NOT NULL,\
        quantity INT NOT NULL,\
        price_per_unit DECIMAL(10, 2) NOT NULL,\
        packed TINYINT(1) DEFAULT 0,\
        FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE\
    );")
        # ---------------- SUPPLIER TABLE ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS supplier (
            supplier_id INT AUTO_INCREMENT PRIMARY KEY,
            supplier_name VARCHAR(60) NOT NULL,
            contact_person VARCHAR(60),
            phone BIGINT,
            email VARCHAR(100) UNIQUE,
            city VARCHAR(40),
            password VARCHAR(100) NOT NULL,
            approved TINYINT(1) DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Add supplier assignment and reorder quantity to existing products

    cur.execute("SHOW COLUMNS FROM product LIKE 'supplier_id'")
    if cur.fetchone():
        cur.execute("""
            ALTER TABLE product
            DROP COLUMN supplier_id
        """)

    cur.execute("SHOW COLUMNS FROM product LIKE 'reorder_qty'")
    if not cur.fetchone():
        cur.execute("""
            ALTER TABLE product
            ADD COLUMN reorder_qty INT DEFAULT 10
        """)


    cur.execute("""
        CREATE TABLE IF NOT EXISTS product_suppliers (
            product_id INT NOT NULL,
            supplier_id INT NOT NULL,

            PRIMARY KEY (product_id, supplier_id),

            FOREIGN KEY (product_id)
                REFERENCES product(product_id)
                ON DELETE CASCADE,

            FOREIGN KEY (supplier_id)
                REFERENCES supplier(supplier_id)
                ON DELETE CASCADE
        )
    """)
    # ---------------- SUPPLY REQUESTS ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS supply_requests (
            request_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id INT NOT NULL,
            supplier_id INT NOT NULL,
            requested_qty INT NOT NULL,
            request_type VARCHAR(20) NOT NULL,
            scheduled_month DATE NULL,
            status VARCHAR(20) DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ON UPDATE CURRENT_TIMESTAMP,
            UNIQUE KEY unique_monthly_request
                (product_id, supplier_id, request_type, scheduled_month)
        )
    """)

    # ---------------- MONTHLY SUPPLY RULES ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS monthly_supply_rules (
            rule_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id INT NOT NULL,
            supplier_id INT NOT NULL,
            quantity INT NOT NULL,
            day_of_month INT NOT NULL DEFAULT 1,
            active TINYINT(1) DEFAULT 1
        )
    """)

        # ---------------- SUPPLIER QUOTATIONS ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS supply_quotations (
            quotation_id INT AUTO_INCREMENT PRIMARY KEY,
            request_id INT NOT NULL UNIQUE,
            supplier_id INT NOT NULL,
            status VARCHAR(20) DEFAULT 'Negotiating',
            agreed_unit_cost DECIMAL(10,2) NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                ON UPDATE CURRENT_TIMESTAMP,

            FOREIGN KEY (request_id)
                REFERENCES supply_requests(request_id),

            FOREIGN KEY (supplier_id)
                REFERENCES supplier(supplier_id)
        )
    """)

    # ---------------- QUOTATION OFFER HISTORY ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS quotation_offers (
            offer_id INT AUTO_INCREMENT PRIMARY KEY,
            quotation_id INT NOT NULL,
            offered_by VARCHAR(10) NOT NULL,
            unit_cost DECIMAL(10,2) NOT NULL,
            offer_status VARCHAR(20) DEFAULT 'Pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            responded_at TIMESTAMP NULL,

            FOREIGN KEY (quotation_id)
                REFERENCES supply_quotations(quotation_id)
                ON DELETE CASCADE
        )
    """)


    # ---------------- ADMIN TABLE ----------------

    cur.execute("""
        CREATE TABLE IF NOT EXISTS admin (
            admin_id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)



    conn.commit()

def insertcust(name, gender, age, mno, city,pwd):
    connect()
    cur.execute("SELECT cust_id FROM cust;")
    res=cur.fetchall()
    if res==[]:
        custid = 101
    else:
        reslst=list(res[-1])
        custid = reslst[0]+1
    cur.execute(f"INSERT INTO cust VALUES({custid},'{name}', '{gender}', {age},{mno},'{city}','{pwd}');")
    conn.commit()
    conn.close()
    #print(custid)

def update(table,value,col,newvalue):
    connect()
    cur.execute(f"UPDATE {table} SET {col}='{newvalue}' WHERE cust_id='{value}';")
    conn.close()

def delete(table,value):
    connect()
    cur.execute(f"DELETE FROM {table} WHERE cust_id = '{value}'")
    conn.close()
    
def auth_cust(mno,pwd):
    connect()
    cur.execute("SELECT mno, password FROM cust;")
    res = cur.fetchall()
    #print(res)
    for i in res:
        #print(i)
        if i[0] == int(mno) and i[1] == pwd:
            #print(i)
            conn.close()
            return "success"
    conn.close()

def custname(mno):
    connect()
    cur.execute(f"SELECT cust_name FROM cust WHERE mno = {mno};")
    res = cur.fetchall()
    conn.close()
    return res[0][0]

def empname(empid):
    connect()
    cur.execute(f"SELECT emp_name FROM emp WHERE emp_id = {empid};")
    res = cur.fetchall()
    conn.close()
    return res[0][0]

def insertproduct(name, rate):
    connect()

    cur.execute("""
        INSERT INTO product (product_name, rate, stock)
        VALUES (%s, %s, 0)
    """, (name, rate))

    conn.commit()
    cur.close()
    conn.close()

def cart(id=None,name=None):
    connect()
    if name and not id:
        cur.execute(f"SELECT * FROM product WHERE product_name = '{name}';")
        res = cur.fetchall()
        conn.close()
        return res
    elif id and not name:
        cur.execute(f"SELECT * FROM product WHERE product_id = {int(id)};")
        res = cur.fetchall()
        conn.close()
        return res
    else:
        conn.close()
        return "error"
    
    conn.close()

def products():
    connect()

    cur.execute("""
        SELECT product_id, product_name, rate, stock
        FROM product
    """)

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def insertemp(name, gender, age, mno, city,pwd,sal,pfp):
    connect()
    cur.execute("SELECT emp_id FROM emp;")
    res=cur.fetchall()
    if res==[]:
        custid = 101
    else:
        reslst=list(res[-1])
        custid = reslst[0]+1
    with open(pfp, "rb") as file:
        binary_pfp = file.read().hex()
    cur.execute(f"INSERT INTO emp VALUES({custid},'{name}', '{gender}', {age},{mno},'{city}','{pwd}', {sal}, X'{binary_pfp}');")
    conn.commit()
    conn.close()

def auth_emp(empid,pwd):
    connect()
    cur.execute("SELECT emp_id, password FROM emp;")
    res = cur.fetchall()
    #print(res)
    for i in res:
        #print(i)
        if i[0] == int(empid) and i[1] == pwd:
            #print(i)
            conn.close()
            return "success"
    conn.close()

def save_order(mno, total, item_list):
    connect()
    cur.execute(f"SELECT cust_id FROM cust WHERE mno = {mno}")
    crow = cur.fetchall()
    cid = crow[0][0]

    cur.execute(f"INSERT INTO orders(user_id, total_price) VALUES ({cid}, {total});")
    conn.commit()
    cur.execute(f"SELECT order_id FROM orders;")
    res = cur.fetchall()
    ordid = res[-1][0]
    for item in item_list:
        cur.execute(f"INSERT INTO order_items(order_id, product_id, quantity, price_per_unit) VALUES ({ordid}, {item[0]}, {item[1]}, {item[2]});")
    conn.commit()
    conn.close()

    return ordid

def orders():
    connect()
    cur.execute("SELECT o.order_id, c.cust_name, o.total_price FROM orders AS o, cust AS c WHERE c.cust_id = o.user_id;")
    cursor = cur.fetchall()
    conn.close()
    return cursor

def get_order_status(order_id):

    connect()

    cur.execute(
        "SELECT status FROM orders WHERE order_id = %s",
        (order_id,)
    )

    result = cur.fetchone()

    cur.close()
    conn.close()

    if result:
        return result[0]

    return "Processing"

def get_order_items(order_id):

    connect()

    query = """
        SELECT
            oi.product_id,
            p.product_name,
            oi.quantity,
            oi.price_per_unit,
            oi.packed
        FROM order_items oi
        JOIN product p
            ON oi.product_id = p.product_id
        WHERE oi.order_id = %s
    """

    cur.execute(
        query,
        (order_id,)
    )

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def all_items_packed(order_id):

    connect()

    cur.execute(
        """
        SELECT COUNT(*)
        FROM order_items
        WHERE order_id = %s
        AND packed = 0
        """,
        (order_id,)
    )

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result[0] == 0

def mark_item_packed(order_id, product_id):

    connect()

    try:
        conn.start_transaction()

        cur.execute("""
            SELECT quantity, packed
            FROM order_items
            WHERE order_id = %s AND product_id = %s
            FOR UPDATE
        """, (order_id, product_id))

        item = cur.fetchone()

        if not item:
            conn.rollback()
            return "item_not_found"

        quantity, packed = item

        if packed:
            conn.rollback()
            return "already_packed"

        # Fetch stock and reorder quantity
        cur.execute("""
            SELECT stock, reorder_qty
            FROM product
            WHERE product_id = %s
            FOR UPDATE
        """, (product_id,))

        product = cur.fetchone()

        if not product:
            conn.rollback()
            return "product_not_found"

        stock, reorder_qty = product

        if stock < quantity:
            conn.rollback()
            return "insufficient_stock"

        new_stock = stock - quantity

        # Update product stock
        cur.execute("""
            UPDATE product
            SET stock = %s
            WHERE product_id = %s
        """, (new_stock, product_id))

        # Mark item as packed
        cur.execute("""
            UPDATE order_items
            SET packed = 1
            WHERE order_id = %s AND product_id = %s
        """, (order_id, product_id))

        # Automatically request stock when it reaches zero
        if new_stock == 0:

            # Get all suppliers assigned to this product
            cur.execute("""
                SELECT supplier_id
                FROM product_suppliers
                WHERE product_id = %s
            """, (product_id,))

            suppliers = cur.fetchall()

            for supplier in suppliers:

                supplier_id = supplier[0]

                # Check whether an active automatic request already exists
                cur.execute("""
                    SELECT request_id
                    FROM supply_requests
                    WHERE product_id = %s
                    AND supplier_id = %s
                    AND request_type = 'Automatic'
                    AND status NOT IN (
                        'Received',
                        'Rejected',
                        'Cancelled'
                    )
                """, (product_id, supplier_id))

                if not cur.fetchone():

                    cur.execute("""
                        INSERT INTO supply_requests
                        (
                            product_id,
                            supplier_id,
                            requested_qty,
                            request_type
                        )
                        VALUES (%s, %s, %s, 'Automatic')
                    """, (
                        product_id,
                        supplier_id,
                        reorder_qty
                    ))

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def update_order_status(order_id, status):

    connect()

    cur.execute(
        """
        UPDATE orders
        SET status = %s
        WHERE order_id = %s
        """,
        (status, order_id)
    )

    conn.commit()

    cur.close()
    conn.close()

def customers():
    connect()

    cur.execute("""
        SELECT cust_id, cust_name, gender, age, mno, city
        FROM cust
    """)

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def update_customer(cust_id, name, gender, age, mno, city):

    connect()

    cur.execute("""
        UPDATE cust
        SET
            cust_name = %s,
            gender = %s,
            age = %s,
            mno = %s,
            city = %s
        WHERE cust_id = %s
    """, (
        name,
        gender,
        age,
        mno,
        city,
        cust_id
    ))

    conn.commit()

    cur.close()
    conn.close()

def update_stock(product_id, amount):
    connect()

    cur.execute("""
        UPDATE product
        SET stock = stock + %s
        WHERE product_id = %s
    """, (amount, product_id))

    conn.commit()

    cur.close()
    conn.close()

def get_employee_details(emp_id):
    connect()

    cur.execute("""
        SELECT emp_id, emp_name, gender, age, mno, city, salary, photo
        FROM emp
        WHERE emp_id = %s
    """, (emp_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result

def change_employee_password(emp_id, current_password, new_password):
    connect()

    cur.execute("""
        SELECT password
        FROM emp
        WHERE emp_id = %s
    """, (emp_id,))

    result = cur.fetchone()

    if not result:
        cur.close()
        conn.close()
        return "not_found"

    if result[0] != current_password:
        cur.close()
        conn.close()
        return "wrong_password"
    import password
    new_enc_pass = password.encrypt(new_password)
    cur.execute("""
        UPDATE emp
        SET password = %s
        WHERE emp_id = %s
    """, (new_enc_pass, emp_id))

    conn.commit()

    cur.close()
    conn.close()

    return "success"

def register_supplier(name, contact, phone, email, city, pwd):
    connect()

    cur.execute("""
        INSERT INTO supplier
        (supplier_name, contact_person, phone, email, city, password)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (name, contact, phone, email, city, pwd))

    supplier_id = cur.lastrowid

    conn.commit()
    cur.close()
    conn.close()

    return supplier_id

def auth_supplier(supplier_id, pwd):
    connect()

    cur.execute("""
        SELECT supplier_id
        FROM supplier
        WHERE supplier_id = %s
        AND password = %s
        AND approved = 1
    """, (supplier_id, pwd))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return "success" if result else "failed"

def supplier_name(supplier_id):
    connect()

    cur.execute("""
        SELECT supplier_name
        FROM supplier
        WHERE supplier_id = %s
    """, (supplier_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result[0] if result else "Supplier"

def assign_product_supplier(product_id, supplier_id, reorder_qty=10):
    connect()

    cur.execute("""
        UPDATE product
        SET supplier_id = %s,
            reorder_qty = %s
        WHERE product_id = %s
    """, (supplier_id, reorder_qty, product_id))

    conn.commit()

    updated = cur.rowcount

    cur.close()
    conn.close()

    return updated > 0

def generate_automatic_supply_requests():
    connect()

    cur.execute("""
        SELECT product_id, supplier_id, reorder_qty
        FROM product
        WHERE stock <= 0
        AND supplier_id IS NOT NULL
    """)

    products_to_check = cur.fetchall()

    created = 0

    for product_id, supplier_id, reorder_qty in products_to_check:

        cur.execute("""
            SELECT request_id
            FROM supply_requests
            WHERE product_id = %s
            AND supplier_id = %s
            AND request_type = 'Automatic'
            AND status NOT IN ('Received', 'Rejected', 'Cancelled')
        """, (product_id, supplier_id))

        existing = cur.fetchone()

        if not existing:
            cur.execute("""
                INSERT INTO supply_requests
                (product_id, supplier_id, requested_qty, request_type)
                VALUES (%s, %s, %s, 'Automatic')
            """, (
                product_id,
                supplier_id,
                reorder_qty
            ))

            created += 1

    conn.commit()
    cur.close()
    conn.close()

    return created

def get_supplier_requests(supplier_id):
    connect()

    cur.execute("""
        SELECT
            sr.request_id,
            p.product_id,
            p.product_name,
            sr.requested_qty,
            sr.request_type,
            sr.status,
            sr.created_at
        FROM supply_requests sr
        JOIN product p ON sr.product_id = p.product_id
        WHERE sr.supplier_id = %s
        ORDER BY sr.created_at DESC
    """, (supplier_id,))

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def update_supplier_request(request_id, supplier_id, new_status):

    transitions = {
        "Pending": ["Accepted", "Rejected"],
        "Accepted": ["Dispatched"],
        "Dispatched": ["Delivered"]
    }

    if new_status not in ("Accepted", "Rejected", "Dispatched", "Delivered"):
        return "invalid_status"

    connect()

    cur.execute("""
        SELECT status
        FROM supply_requests
        WHERE request_id = %s
        AND supplier_id = %s
    """, (request_id, supplier_id))

    result = cur.fetchone()

    if not result:
        cur.close()
        conn.close()
        return "not_found"

    current_status = result[0]

    if new_status not in transitions.get(current_status, []):
        cur.close()
        conn.close()
        return "invalid_transition"

    cur.execute("""
        UPDATE supply_requests
        SET status = %s
        WHERE request_id = %s
        AND supplier_id = %s
    """, (new_status, request_id, supplier_id))

    conn.commit()
    cur.close()
    conn.close()

    return "success"

def get_supplier_requests_by_status(supplier_id, statuses):

    if not statuses:
        return []

    connect()

    placeholders = ",".join(["%s"] * len(statuses))

    query = f"""
        SELECT
            sr.request_id,
            p.product_id,
            p.product_name,
            sr.requested_qty,
            sr.request_type,
            sr.status,
            sr.created_at
        FROM supply_requests sr
        JOIN product p ON sr.product_id = p.product_id
        WHERE sr.supplier_id = %s
        AND sr.status IN ({placeholders})
        ORDER BY sr.created_at DESC
    """

    cur.execute(query, (supplier_id, *statuses))

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def get_supplier_request_counts(supplier_id):

    connect()

    cur.execute("""
        SELECT
            SUM(status = 'Pending'),
            SUM(status IN ('Accepted', 'Dispatched')),
            SUM(status = 'Delivered'),
            SUM(status = 'Rejected')
        FROM supply_requests
        WHERE supplier_id = %s
    """, (supplier_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return tuple(value or 0 for value in result)

def get_supplier_request_details(request_id, supplier_id):

    connect()

    cur.execute("""
        SELECT
            sr.request_id,
            p.product_name,
            sr.requested_qty,
            sr.request_type,
            sr.status,
            sr.created_at
        FROM supply_requests sr
        JOIN product p ON sr.product_id = p.product_id
        WHERE sr.request_id = %s
        AND sr.supplier_id = %s
    """, (request_id, supplier_id))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result

def get_supplier_details(supplier_id):
    connect()

    cur.execute("""
        SELECT supplier_id, supplier_name, contact_person,
               phone, email, city
        FROM supplier
        WHERE supplier_id = %s
    """, (supplier_id,))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result

def update_supplier_details(
    supplier_id, name, contact, phone, email, city
):
    connect()

    try:
        cur.execute("""
            UPDATE supplier
            SET supplier_name = %s,
                contact_person = %s,
                phone = %s,
                email = %s,
                city = %s
            WHERE supplier_id = %s
        """, (
            name, contact, phone, email, city, supplier_id
        ))

        conn.commit()

        return "success" if cur.rowcount > 0 else "not_found"

    except sql.IntegrityError:
        conn.rollback()
        return "duplicate_email"

    finally:
        cur.close()
        conn.close()

def change_supplier_password(
    supplier_id, current_password, new_password
):
    import password

    current_enc = password.encrypt(current_password)
    new_enc = password.encrypt(new_password)

    connect()

    try:
        cur.execute("""
            SELECT password
            FROM supplier
            WHERE supplier_id = %s
        """, (supplier_id,))

        result = cur.fetchone()

        if not result:
            return "not_found"

        if result[0] != current_enc:
            return "wrong_password"

        cur.execute("""
            UPDATE supplier
            SET password = %s
            WHERE supplier_id = %s
        """, (new_enc, supplier_id))

        conn.commit()

        return "success"

    finally:
        cur.close()
        conn.close()

def submit_supplier_quotation(request_id, supplier_id, unit_cost):
    connect()

    try:
        if float(unit_cost) <= 0:
            return "invalid_price"

        conn.start_transaction()

        cur.execute("""
            SELECT requested_qty, status
            FROM supply_requests
            WHERE request_id = %s
            AND supplier_id = %s
            FOR UPDATE
        """, (request_id, supplier_id))

        request = cur.fetchone()

        if not request:
            conn.rollback()
            return "not_found"

        if request[1] != "Pending":
            conn.rollback()
            return "request_not_open"

        cur.execute("""
            SELECT quotation_id
            FROM supply_quotations
            WHERE request_id = %s
        """, (request_id,))

        if cur.fetchone():
            conn.rollback()
            return "quotation_exists"

        cur.execute("""
            INSERT INTO supply_quotations
            (request_id, supplier_id)
            VALUES (%s, %s)
        """, (request_id, supplier_id))

        quotation_id = cur.lastrowid

        cur.execute("""
            INSERT INTO quotation_offers
            (quotation_id, offered_by, unit_cost)
            VALUES (%s, 'Supplier', %s)
        """, (quotation_id, unit_cost))

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def counter_supplier_quotation(
    quotation_id, supplier_id, unit_cost
):
    return create_quotation_counteroffer(
        quotation_id, "Supplier", supplier_id, unit_cost
    )

def counter_admin_quotation(
    quotation_id, unit_cost
):
    return create_quotation_counteroffer(
        quotation_id, "Admin", None, unit_cost
    )

def create_quotation_counteroffer(
    quotation_id, sender, supplier_id, unit_cost
):
    connect()

    try:
        if float(unit_cost) <= 0:
            return "invalid_price"

        conn.start_transaction()

        query = """
            SELECT q.status, q.supplier_id,
                   sr.status
            FROM supply_quotations q
            JOIN supply_requests sr
                ON q.request_id = sr.request_id
            WHERE q.quotation_id = %s
            FOR UPDATE
        """

        cur.execute(query, (quotation_id,))
        quotation = cur.fetchone()

        if not quotation:
            conn.rollback()
            return "not_found"

        q_status, owner_id, request_status = quotation

        if supplier_id is not None and owner_id != supplier_id:
            conn.rollback()
            return "not_found"

        if q_status != "Negotiating":
            conn.rollback()
            return "not_negotiating"

        if request_status != "Pending":
            conn.rollback()
            return "request_not_open"

        cur.execute("""
            SELECT offer_id, offered_by
            FROM quotation_offers
            WHERE quotation_id = %s
            AND offer_status = 'Pending'
            FOR UPDATE
        """, (quotation_id,))

        previous_offer = cur.fetchone()

        if not previous_offer:
            conn.rollback()
            return "no_pending_offer"

        if previous_offer[1] == sender:
            conn.rollback()
            return "wait_for_other_party"

        cur.execute("""
            UPDATE quotation_offers
            SET offer_status = 'Superseded',
                responded_at = CURRENT_TIMESTAMP
            WHERE offer_id = %s
        """, (previous_offer[0],))

        cur.execute("""
            INSERT INTO quotation_offers
            (quotation_id, offered_by, unit_cost)
            VALUES (%s, %s, %s)
        """, (quotation_id, sender, unit_cost))

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def respond_to_quotation(
    quotation_id, supplier_id, decision
):
    return process_quotation_response(
        quotation_id, "Supplier", supplier_id, decision
    )

def admin_respond_to_quotation(quotation_id, decision):
    return process_quotation_response(
        quotation_id, "Admin", None, decision
    )

def process_quotation_response(
    quotation_id, responder, supplier_id, decision
):
    if decision not in ("Accepted", "Rejected"):
        return "invalid_decision"

    connect()

    try:
        conn.start_transaction()

        cur.execute("""
            SELECT q.supplier_id, q.status, sr.status
            FROM supply_quotations q
            JOIN supply_requests sr
                ON q.request_id = sr.request_id
            WHERE q.quotation_id = %s
            FOR UPDATE
        """, (quotation_id,))

        quotation = cur.fetchone()

        if not quotation:
            conn.rollback()
            return "not_found"

        owner_id, q_status, request_status = quotation

        if supplier_id is not None and owner_id != supplier_id:
            conn.rollback()
            return "not_found"

        if q_status != "Negotiating":
            conn.rollback()
            return "not_negotiating"

        if request_status != "Pending":
            conn.rollback()
            return "request_not_open"

        cur.execute("""
            SELECT offer_id, offered_by, unit_cost
            FROM quotation_offers
            WHERE quotation_id = %s
            AND offer_status = 'Pending'
            FOR UPDATE
        """, (quotation_id,))

        offer = cur.fetchone()

        if not offer:
            conn.rollback()
            return "no_pending_offer"

        offer_id, sender, unit_cost = offer

        if sender == responder:
            conn.rollback()
            return "cannot_respond_to_own_offer"

        cur.execute("""
            UPDATE quotation_offers
            SET offer_status = %s,
                responded_at = CURRENT_TIMESTAMP
            WHERE offer_id = %s
        """, (decision, offer_id))

        if decision == "Accepted":

            cur.execute("""
                UPDATE supply_quotations
                SET status = 'Agreed',
                    agreed_unit_cost = %s
                WHERE quotation_id = %s
            """, (unit_cost, quotation_id))

            cur.execute("""
                UPDATE supply_requests
                SET status = 'Accepted'
                WHERE request_id = (
                    SELECT request_id
                    FROM supply_quotations
                    WHERE quotation_id = %s
                )
            """, (quotation_id,))

        else:
            cur.execute("""
                UPDATE supply_quotations
                SET status = 'Rejected'
                WHERE quotation_id = %s
            """, (quotation_id,))

            cur.execute("""
                UPDATE supply_requests
                SET status = 'Rejected'
                WHERE request_id = (
                    SELECT request_id
                    FROM supply_quotations
                    WHERE quotation_id = %s
                )
            """, (quotation_id,))

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_supplier_quotations(supplier_id):
    connect()

    cur.execute("""
        SELECT
            q.quotation_id,
            sr.request_id,
            p.product_name,
            sr.requested_qty,
            q.status,
            q.agreed_unit_cost,
            q.created_at
        FROM supply_quotations q
        JOIN supply_requests sr
            ON q.request_id = sr.request_id
        JOIN product p
            ON sr.product_id = p.product_id
        WHERE q.supplier_id = %s
        ORDER BY q.created_at DESC
    """, (supplier_id,))

    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def get_quotation_history(quotation_id, supplier_id=None):
    connect()

    query = """
        SELECT
            qo.offer_id,
            qo.offered_by,
            qo.unit_cost,
            qo.offer_status,
            qo.created_at,
            qo.responded_at
        FROM quotation_offers qo
        JOIN supply_quotations q
            ON qo.quotation_id = q.quotation_id
        WHERE q.quotation_id = %s
    """

    params = [quotation_id]

    if supplier_id is not None:
        query += " AND q.supplier_id = %s"
        params.append(supplier_id)

    query += " ORDER BY qo.created_at ASC, qo.offer_id ASC"

    cur.execute(query, tuple(params))
    result = cur.fetchall()

    cur.close()
    conn.close()

    return result

def create_admin_account(username, pwd):
    import password

    connect()

    try:
        encrypted_password = password.encrypt(pwd)

        cur.execute("""
            INSERT INTO admin (username, password)
            VALUES (%s, %s)
        """, (username, encrypted_password))

        conn.commit()
        return "success"

    except sql.IntegrityError:
        conn.rollback()
        return "username_exists"

    finally:
        cur.close()
        conn.close()

def auth_admin(username, pwd):
    import password

    encrypted_password = password.encrypt(pwd)

    connect()

    cur.execute("""
        SELECT admin_id
        FROM admin
        WHERE username = %s
        AND password = %s
    """, (username, encrypted_password))

    result = cur.fetchone()

    cur.close()
    conn.close()

    return result[0] if result else None

def get_admin_dashboard_stats():

    connect()

    try:
        cur.execute("""
            SELECT

                (SELECT COUNT(*)
                 FROM product),

                (SELECT COUNT(*)
                 FROM emp),

                (SELECT COUNT(*)
                 FROM supplier),

                (SELECT COUNT(*)
                 FROM product
                 WHERE stock <= COALESCE(reorder_qty, 10)),

                (SELECT COUNT(*)
                 FROM supply_requests
                 WHERE status = 'Pending'),

                (SELECT COUNT(*)
                 FROM supply_quotations
                 WHERE status = 'Negotiating'),

                (SELECT COUNT(*)
                 FROM supply_requests
                 WHERE status = 'Delivered')

        """)

        result = cur.fetchone()

        return {
            "products": result[0] or 0,
            "employees": result[1] or 0,
            "suppliers": result[2] or 0,
            "low_stock": result[3] or 0,
            "pending_requests": result[4] or 0,
            "pending_quotations": result[5] or 0,
            "awaiting_receipt": result[6] or 0
        }

    finally:
        cur.close()
        conn.close()

def products():

    connect()

    try:
        cur.execute("""
            SELECT product_id, product_name, rate, stock, reorder_qty
            FROM product
            ORDER BY product_id
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def add_product(product_name, rate, stock, reorder_qty):

    connect()

    try:
        cur.execute("""
            INSERT INTO product
            (product_name, rate, stock, reorder_qty)
            VALUES (%s, %s, %s, %s)
        """, (product_name, rate, stock, reorder_qty))

        product_id = cur.lastrowid

        conn.commit()
        return product_id

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def update_product(product_id, product_name, rate, stock, reorder_qty):

    connect()

    try:
        cur.execute("""
            UPDATE product
            SET product_name = %s,
                rate = %s,
                stock = %s,
                reorder_qty = %s
            WHERE product_id = %s
        """, (
            product_name,
            rate,
            stock,
            reorder_qty,
            product_id
        ))

        if cur.rowcount == 0:
            # A matching product may exist even if its values did not change.
            cur.execute("""
                SELECT product_id
                FROM product
                WHERE product_id = %s
            """, (product_id,))

            if not cur.fetchone():
                raise Exception("Product not found.")

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def remove_product(product_id):

    connect()

    try:
        # Prevent deletion if the product is used in order history.
        cur.execute("""
            SELECT COUNT(*)
            FROM order_items
            WHERE product_id = %s
        """, (product_id,))

        order_count = cur.fetchone()[0]

        # Prevent deletion if supply requests refer to it.
        cur.execute("""
            SELECT COUNT(*)
            FROM supply_requests
            WHERE product_id = %s
        """, (product_id,))

        request_count = cur.fetchone()[0]

        # Prevent deletion if a monthly supply rule refers to it.
        cur.execute("""
            SELECT COUNT(*)
            FROM monthly_supply_rules
            WHERE product_id = %s
        """, (product_id,))

        rule_count = cur.fetchone()[0]

        if order_count or request_count or rule_count:
            raise Exception(
                "This product is linked to existing orders or "
                "supply records and cannot be deleted."
            )

        cur.execute("""
            DELETE FROM product
            WHERE product_id = %s
        """, (product_id,))

        if cur.rowcount == 0:
            raise Exception("Product not found.")

        conn.commit()
        return True

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_product_suppliers(product_id):

    connect()

    try:
        cur.execute("""
            SELECT s.supplier_id, s.supplier_name
            FROM product_suppliers ps
            JOIN supplier s
                ON ps.supplier_id = s.supplier_id
            WHERE ps.product_id = %s
            ORDER BY s.supplier_name
        """, (product_id,))

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def get_all_suppliers():

    connect()

    try:
        cur.execute("""
            SELECT supplier_id, supplier_name
            FROM supplier
            WHERE approved = 1
            ORDER BY supplier_name
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def set_product_suppliers(product_id, supplier_ids):

    connect()

    try:
        cur.execute("""
            DELETE FROM product_suppliers
            WHERE product_id = %s
        """, (product_id,))

        for supplier_id in supplier_ids:
            cur.execute("""
                INSERT INTO product_suppliers
                (product_id, supplier_id)
                VALUES (%s, %s)
            """, (product_id, supplier_id))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def create_admin_supply_requests(product_id, supplier_ids,
                                 quantity, request_type,
                                 scheduled_month=None):

    connect()

    try:
        if not supplier_ids:
            raise Exception("Select at least one supplier.")

        if quantity <= 0:
            raise Exception("Quantity must be greater than zero.")

        cur.execute("""
            SELECT product_id
            FROM product
            WHERE product_id = %s
        """, (product_id,))

        if not cur.fetchone():
            raise Exception("Product not found.")

        created = []

        for supplier_id in supplier_ids:

            cur.execute("""
                SELECT supplier_id
                FROM product_suppliers
                WHERE product_id = %s
                  AND supplier_id = %s
            """, (product_id, supplier_id))

            if not cur.fetchone():
                raise Exception(
                    f"Supplier {supplier_id} is not assigned "
                    "to this product."
                )

            cur.execute("""
                INSERT INTO supply_requests
                (product_id, supplier_id, requested_qty,
                 request_type, scheduled_month)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                product_id,
                supplier_id,
                quantity,
                request_type,
                scheduled_month
            ))

            created.append(cur.lastrowid)

        conn.commit()
        return created

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_all_admin_supply_requests():

    connect()

    try:
        cur.execute("""
            SELECT
                r.request_id,
                p.product_name,
                s.supplier_name,
                r.requested_qty,
                r.request_type,
                r.scheduled_month,
                r.status,
                r.created_at
            FROM supply_requests r
            JOIN product p
                ON r.product_id = p.product_id
            JOIN supplier s
                ON r.supplier_id = s.supplier_id
            ORDER BY r.created_at DESC
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def get_all_admin_quotations():
    connect()

    try:
        cur.execute("""
            SELECT
                q.quotation_id,
                sr.request_id,
                p.product_name,
                s.supplier_name,
                sr.requested_qty,
                sr.request_type,
                q.status,
                q.agreed_unit_cost,

                (
                    SELECT qo.unit_cost
                    FROM quotation_offers qo
                    WHERE qo.quotation_id = q.quotation_id
                    AND qo.offer_status = 'Pending'
                    ORDER BY qo.offer_id DESC
                    LIMIT 1
                ) AS current_offer,

                (
                    SELECT qo.offered_by
                    FROM quotation_offers qo
                    WHERE qo.quotation_id = q.quotation_id
                    AND qo.offer_status = 'Pending'
                    ORDER BY qo.offer_id DESC
                    LIMIT 1
                ) AS offered_by

            FROM supply_quotations q

            JOIN supply_requests sr
                ON q.request_id = sr.request_id

            JOIN product p
                ON sr.product_id = p.product_id

            JOIN supplier s
                ON q.supplier_id = s.supplier_id

            ORDER BY q.created_at DESC
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def get_admin_deliveries():

    connect()

    try:
        cur.execute("""
            SELECT
                sr.request_id,
                p.product_id,
                p.product_name,
                s.supplier_name,
                sr.requested_qty,
                sr.status,
                sr.created_at
            FROM supply_requests sr
            JOIN product p
                ON sr.product_id = p.product_id
            JOIN supplier s
                ON sr.supplier_id = s.supplier_id
            WHERE sr.status IN (
                'Accepted',
                'Dispatched',
                'Delivered'
            )
            ORDER BY sr.created_at DESC
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def admin_confirm_delivery(request_id):

    connect()

    try:
        conn.start_transaction()

        cur.execute("""
            SELECT product_id, requested_qty, status
            FROM supply_requests
            WHERE request_id = %s
            FOR UPDATE
        """, (request_id,))

        request = cur.fetchone()

        if not request:
            conn.rollback()
            return "not_found"

        product_id, quantity, status = request

        if status == "Received":
            conn.rollback()
            return "already_received"

        if status != "Delivered":
            conn.rollback()
            return "not_delivered"

        # Increase product stock only after Admin confirmation.
        cur.execute("""
            UPDATE product
            SET stock = stock + %s
            WHERE product_id = %s
        """, (quantity, product_id))

        if cur.rowcount == 0:
            conn.rollback()
            return "product_not_found"

        # Close the supply request.
        cur.execute("""
            UPDATE supply_requests
            SET status = 'Received'
            WHERE request_id = %s
        """, (request_id,))

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_admin_supply_history():
    connect()
    try:
        cur.execute("""
            SELECT
                sr.request_id,
                p.product_name,
                s.supplier_name,
                sr.requested_qty,
                sr.request_type,
                sr.scheduled_month,
                sr.status,
                q.agreed_unit_cost,
                sr.created_at
            FROM supply_requests sr
            JOIN product p
                ON sr.product_id = p.product_id
            JOIN supplier s
                ON sr.supplier_id = s.supplier_id
            LEFT JOIN supply_quotations q
                ON sr.request_id = q.request_id
            WHERE sr.status IN ('Received', 'Rejected')
            ORDER BY sr.created_at DESC
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def get_all_employees():

    connect()

    try:
        cur.execute("""
            SELECT
                emp_id,
                emp_name,
                gender,
                age,
                mno,
                city,
                salary
            FROM emp
            ORDER BY emp_id
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def add_employee(name, gender, age, mno, city,
                 pwd, salary, photo_path=None):

    connect()

    try:
        cur.execute("SELECT COALESCE(MAX(emp_id), 100) + 1 FROM emp")
        emp_id = cur.fetchone()[0]

        photo_data = None

        if photo_path:
            with open(photo_path, "rb") as file:
                photo_data = file.read()

        cur.execute("""
            INSERT INTO emp
            (emp_id, emp_name, gender, age, mno,
             city, password, salary, photo)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            emp_id, name, gender, age, mno,
            city, pwd, salary, photo_data
        ))

        conn.commit()
        return emp_id

    except sql.IntegrityError:
        conn.rollback()
        return "duplicate_mobile"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def update_employee(emp_id, name, gender, age,
                    mno, city, salary, photo_path=None):

    connect()

    try:

        if photo_path:
            with open(photo_path, "rb") as file:
                photo_data = file.read()

            cur.execute("""
                UPDATE emp
                SET emp_name = %s,
                    gender = %s,
                    age = %s,
                    mno = %s,
                    city = %s,
                    salary = %s,
                    photo = %s
                WHERE emp_id = %s
            """, (
                name, gender, age, mno,
                city, salary, photo_data, emp_id
            ))

        else:
            cur.execute("""
                UPDATE emp
                SET emp_name = %s,
                    gender = %s,
                    age = %s,
                    mno = %s,
                    city = %s,
                    salary = %s
                WHERE emp_id = %s
            """, (
                name, gender, age,
                mno, city, salary, emp_id
            ))

        if cur.rowcount == 0:
            cur.execute("""
                SELECT emp_id FROM emp
                WHERE emp_id = %s
            """, (emp_id,))

            if not cur.fetchone():
                conn.rollback()
                return "not_found"

        conn.commit()
        return "success"

    except sql.IntegrityError:
        conn.rollback()
        return "duplicate_mobile"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def delete_employee(emp_id):

    connect()

    try:
        cur.execute("""
            DELETE FROM emp
            WHERE emp_id = %s
        """, (emp_id,))

        if cur.rowcount == 0:
            return "not_found"

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_all_suppliers_admin():

    connect()

    try:
        cur.execute("""
            SELECT supplier_id, supplier_name, contact_person,
                   phone, email, city, approved
            FROM supplier
            ORDER BY supplier_id
        """)

        return cur.fetchall()

    finally:
        cur.close()
        conn.close()

def set_supplier_approval(supplier_id, approved):

    connect()

    try:
        cur.execute("""
            UPDATE supplier
            SET approved = %s
            WHERE supplier_id = %s
        """, (approved, supplier_id))

        if cur.rowcount == 0:
            cur.execute("""
                SELECT supplier_id
                FROM supplier
                WHERE supplier_id = %s
            """, (supplier_id,))

            if not cur.fetchone():
                return "not_found"

        conn.commit()
        return "success"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

def get_admin_details(username):
    connect()

    try:
        cur.execute("""
            SELECT admin_id, username
            FROM admin
            WHERE username = %s
        """, (username,))

        return cur.fetchone()

    finally:
        cur.close()
        conn.close()

def update_admin_account(admin_id, username, current_password, new_password=None):
    import password

    connect()

    try:
        current_enc = password.encrypt(current_password)

        cur.execute("""
            SELECT password
            FROM admin
            WHERE admin_id = %s
        """, (admin_id,))

        result = cur.fetchone()

        if not result:
            return "not_found"

        if result[0] != current_enc:
            return "wrong_password"

        if new_password:
            new_enc = password.encrypt(new_password)

            cur.execute("""
                UPDATE admin
                SET username = %s, password = %s
                WHERE admin_id = %s
            """, (username, new_enc, admin_id))
        else:
            cur.execute("""
                UPDATE admin
                SET username = %s
                WHERE admin_id = %s
            """, (username, admin_id))

        conn.commit()
        return "success"

    except sql.IntegrityError:
        conn.rollback()
        return "username_exists"

    except Exception:
        conn.rollback()
        raise

    finally:
        cur.close()
        conn.close()

#insertemp("Rudra", 'M', 17, 1234567890, 'Surat', "lBNPt-UtL7yQFUA9fdONZHdav6giJoCW5qD6NuzdpUM=", 12000, 'F:/Study/School/CS/Final_project/Supermarket(Project)/img/download.png')