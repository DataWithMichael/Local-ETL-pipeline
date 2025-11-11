from dotenv import load_dotenv
import psycopg2 as psycopg
import os
from typing import List, Dict, Any # to assist with type hinting


products = []
couriers = []

load_dotenv()
host_name = os.environ.get("POSTGRES_HOST")
database_name = os.environ.get("POSTGRES_DB")
user_name = os.environ.get("POSTGRES_USER")
user_password = os.environ.get("POSTGRES_PASSWORD")

#def create_tables():
    #     CREATE TABLE person (
    #   person_id INTEGER GENERATED ALWAYS AS IDENTITY,
    #   first_name VARCHAR(255) NOT NULL,
    #   last_name VARCHAR(255) NOT NULL,
    #   age INTEGER,
    #   PRIMARY KEY(person_id)
    # );

# save local data to PostgreSQL database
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
            
            data_values = (product["name"], product["price"], index)

            cursor.execute(sql, data_values)

            connection.commit()

            cursor.close()
            
    except Exception as whoops:
        print('Failed to:', whoops)

def save_cour():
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

            data_values = ('test', 1215456.4456)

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

def load_cour():
    try:
        with psycopg.connect(f"""
            host={host_name}
            dbname={database_name}
            user={user_name}
            password={user_password}
            """) as connection:
            cursor = connection.cursor()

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
