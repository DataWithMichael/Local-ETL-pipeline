from dotenv import load_dotenv
import psycopg2 as psycopg
import os
from typing import List, Dict, Any # to assist with type hinting


load_dotenv()
host_name = os.environ.get("POSTGRES_HOST")
database_name = os.environ.get("POSTGRES_DB")
user_name = os.environ.get("POSTGRES_USER")
user_password = os.environ.get("POSTGRES_PASSWORD")


# save local products data to PostgreSQL database
def save_prod_to_db(product):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            sql = """
                INSERT INTO products (name, price)
                VALUES (%s, %s)
                RETURNING name, price
            """
            
            data_values = (product["name"], product["price"])

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

def update_prod_to_db(product, index):

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = """
                UPDATE products SET name = %s, price = %s WHERE id = %s
            """
            ### update this 
            data_values = (product["name"], product["price"], index)
            ###
            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

# couriers
def save_cour_to_db(courier):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            sql = """
                INSERT INTO couriers (name, phone)
                VALUES (%s, %s)
                RETURNING name, phone
            """

            data_values = (courier["name"], courier["phone"])

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()

    except Exception as whoops:
        print('Failed to:', whoops)

def update_cour_to_db(courier, index):

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = """
                UPDATE couriers SET name = %s, phone = %s WHERE id = %s
            """ # 'WHERE id =' is used in case of duplicate values
            
            data_values = (courier["name"], courier["phone"], index)

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

# orders
def save_order_to_db(order):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            sql = """
                INSERT INTO orders (customer_name, customer_address, customer_phone, courier, time_ordered, status, items)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                RETURNING customer_name, customer_address, customer_phone, courier, time_ordered, status, items
            """
            
            data_values = (order["customer_name"], order["customer_address"], order["customer_phone"], order["courier"], order["time_ordered"], order["status"], order["items"])

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

def update_order_to_db(order, index):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = """
                UPDATE orders SET customer_name = %s, customer_address = %s, customer_phone = %s, courier = %s, time_ordered = %s, status = %s, items = %s WHERE id = %s
            """
            
            data_values = (order["customer_name"], order["customer_address"], order["customer_phone"], order["courier"], order["time_ordered"], order["status"], order["items"], index)

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

def update_status_order(order, index):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = """
                UPDATE order_status SET status = %s WHERE id = %s
            """
            
            data_values = (order["status"], index)

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

# load database data to local machine
def load_prod() -> List[Dict[str, Any]]: # type hinting wanted by Vsc

    products = []

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            # if DB does not exist, creates one
            # if DB does exist, leaves it alone
            cursor.execute('CREATE TABLE IF NOT EXISTS products (' \
            'id INTEGER GENERATED ALWAYS AS IDENTITY,' \
            'name VARCHAR(255) NOT NULL,' \
            'price DECIMAL,' \
            'PRIMARY KEY(id)' \
            ')')
    
            # check if db is empty, if it is, fills it with default products
            cursor.execute("SELECT 1 FROM products LIMIT 1")
            if len(cursor.fetchall()) == 0:

                default_products = [
                    ('Beer', 6.99),
                    ('Croissant', 3.50),
                    ('Burger', 5.50),
                    ('Iced Latte', 6.00),
                    ('Banana', 0.50),
                    ('Water', 0.90),
                ]
                cursor.executemany(
                    "INSERT INTO products (name, price) VALUES (%s, %s)",
                    default_products
                )
                connection.commit()

            cursor.execute('SELECT id, name, price FROM products ORDER BY id')
            rows = cursor.fetchall()

            for row in rows:
                product = {"id": row[0], "name": row[1], "price": row[2]}
            
                products.append(product)

            cursor.close()
            return products
        
            # The connection will automatically close here
    except Exception as whoops:
        print('Failed to:', whoops)
        return [] # so something is ALWAYS returned, so python will not use a 'None' type

def load_cour() -> List[Dict[str, Any]]: # type hinting wanted by Vsc

    couriers = []

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            # if DB does not exist, creates one
            # if DB does exist, leaves it alone
            cursor.execute('CREATE TABLE IF NOT EXISTS couriers (' \
            'id INTEGER GENERATED ALWAYS AS IDENTITY,' \
            'name VARCHAR(255) NOT NULL,' \
            'phone VARCHAR(255),' \
            'PRIMARY KEY(id)' \
            ')')
    
            # check if db is empty, if it is, fills it with default products
            cursor.execute("SELECT 1 FROM couriers LIMIT 1")
            if len(cursor.fetchall()) == 0:

                default_couriers = [
                ('Madara','0789887890'),
                ('Hisoka','0789887891'),
                ('Bob','07878787878'),
                ]
                cursor.executemany(
                    "INSERT INTO couriers (name, phone) VALUES (%s, %s)",
                    default_couriers
                )
                connection.commit()

            cursor.execute('SELECT id, name, phone FROM couriers ORDER BY id')
            rows = cursor.fetchall()

            for row in rows:
                courier = {"id": row[0], "name": row[1], "phone": row[2]}

                couriers.append(courier)

            cursor.close()
            return couriers

            # The connection will automatically close here
    except Exception as whoops:
        print('Failed to:', whoops)
        return []
    
def load_orders():
    orders = []

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            # if DB does not exist, creates one
            # if DB does exist, leaves it alone
            cursor.execute('CREATE TABLE IF NOT EXISTS orders (' \
            'id INTEGER GENERATED ALWAYS AS IDENTITY,' \
            'customer_name VARCHAR(255),' \
            'customer_address VARCHAR(255),' \
            'customer_phone VARCHAR(255),' \
            'courier DECIMAL,' \
            'time_ordered VARCHAR(255),' \
            'status DECIMAL,' \
            'items VARCHAR(255),' \
            'PRIMARY KEY(id)' \
            ')')
    
            # check if db is empty, if it is, fills it with default products
            cursor.execute("SELECT 1 FROM orders LIMIT 1")
            if len(cursor.fetchall()) == 0:

                default_orders = [
                ('Jon Jones', 'Main Street, LONDON', '07987654321', 2, 'Thu Jun 19 14:30:29 2025', 1, '1,2,3'),
                ('Tom Aspinall', 'High Street, Manchester', '02084598765', 1, 'Thu Jun 19 18:00:14 2025', 1, '2,4'),
                ]
                cursor.executemany(
                    "INSERT INTO orders (customer_name, customer_address, customer_phone, courier, time_ordered, status, items) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    default_orders
                )
                connection.commit()

            cursor.execute('SELECT id, customer_name, customer_address, customer_phone, courier, time_ordered, status, items FROM orders ORDER BY id')
            rows = cursor.fetchall()

            for row in rows:
                order = {"id": row[0], "customer_name": row[1], "customer_address": row[2], "customer_phone": row[3], "courier": row[4], "time_ordered": row[5], "status": row[6], "items": row[7]}

                orders.append(order)

            cursor.close()
            return orders

            # The connection will automatically close here
    except Exception as whoops:
        print('Failed to:', whoops)
        return []

def load_order_status():

    order_status = []

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

            # if DB does not exist, creates one
            # if DB does exist, leaves it alone
            cursor.execute('CREATE TABLE IF NOT EXISTS order_status (' \
                'id INTEGER GENERATED ALWAYS AS IDENTITY,' \
                'status VARCHAR(255),' \
                'PRIMARY KEY(id)' \
                ')')
    
            # check if db is empty, if it is, fills it with default products
            cursor.execute("SELECT 1 FROM order_status LIMIT 1")
            if len(cursor.fetchall()) == 0:

                default_statuses = [
                ('preparing',),
                ('out-for-delivery',),
                ('completed',),
                ]
                cursor.executemany(
                    "INSERT INTO order_status (status) VALUES (%s)",
                    default_statuses
                )
                connection.commit()

            cursor.execute('SELECT id, status FROM order_status ORDER BY id')
            rows = cursor.fetchall()

            for row in rows:
                status = {"id": row[0], "status": row[1]}

                order_status.append(status)

            cursor.close()
            return order_status

            # The connection will automatically close here
    except Exception as whoops:
        print('Failed to:', whoops)
        return []

# delete elements from ANY table
def delete_from_db(table_name:str,second_coloumn_name:str, name:str, second_coloumn_value:str):

    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = f"""
            DELETE FROM {table_name} WHERE name = %s AND {second_coloumn_name} = %s
            """
            
            data_values = (name, second_coloumn_value)

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

def delete_order_from_db(table_name:str, id):
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()
            
            sql = f"""
            DELETE FROM {table_name} WHERE id = %s
            """
            data_values = (id)

            cursor.execute(sql, data_values)

            connection.commit()
            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)