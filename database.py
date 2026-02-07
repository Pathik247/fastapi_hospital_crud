import psycopg2
from psycopg2.extras import RealDictCursor
from config import settings

def get_db_connection():
    """Get a database connection"""
    try:
        conn = psycopg2.connect(
            host=settings.DATABASE_HOST,
            port=settings.DATABASE_PORT,
            database=settings.DATABASE_NAME,
            user=settings.DATABASE_USER,
            password=settings.DATABASE_PASSWORD
        )
        return conn
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error while connecting to PostgreSQL: {error}")
        raise

def execute_query(query, params=None, fetch_one=False, fetch_all=True):
    """Execute a SELECT query and return results"""
    conn = get_db_connection()
    cursor = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cursor.execute(query, params)
        if fetch_one:
            result = cursor.fetchone()
        elif fetch_all:
            result = cursor.fetchall()
        else:
            result = None
        cursor.close()
        conn.close()
        return result
    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error executing query: {error}")
        cursor.close()
        conn.close()
        raise

def execute_update(query, params=None):
    """Execute INSERT, UPDATE, or DELETE query"""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        conn.commit()
        cursor.close()
        conn.close()
        return {"success": True}
    except (Exception, psycopg2.DatabaseError) as error:
        conn.rollback()
        print(f"Error executing update: {error}")
        cursor.close()
        conn.close()
        raise

def execute_update_return_id(query, params=None):
    """Execute INSERT query and return the inserted ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(query, params)
        last_id = cursor.fetchone()[0]
        conn.commit()
        cursor.close()
        conn.close()
        return last_id
    except (Exception, psycopg2.DatabaseError) as error:
        conn.rollback()
        print(f"Error executing update: {error}")
        cursor.close()
        conn.close()
        raise
