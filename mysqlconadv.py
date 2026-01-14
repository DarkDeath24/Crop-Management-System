import mysql.connector as mp
import streamlit as st

def connect():
    """Connect to the MySQL database."""
    try:
        con = mp.connect(host='localhost', user='root', passwd='Wordpass', database='project')
        cur = con.cursor()
        return con, cur
    except mp.Error as e:
        st.error(f"MySQL Connection Error: {e}")
        return None, None

def execute(query):
    """Execute a write query (INSERT, UPDATE, DELETE)."""
    con, cur = connect()
    if con and cur:
        try:
            cur.execute(query)
            con.commit()
        except mp.Error as e:
            st.error(f"Execution Error: {e}")
        finally:
            con.close()

def fetchone(query):
    """Execute a SELECT query and return a single row."""
    con, cur = connect()
    if con and cur:
        try:
            cur.execute(query)
            result = cur.fetchone()
            return result
        except mp.Error as e:
            st.error(f"Execution Error: {e}")
            return None
        finally:
            con.close()
    return None

def fetchall(query):
    """Execute a SELECT query and return all rows."""
    con, cur = connect()
    if con and cur:
        try:
            cur.execute(query)
            result = cur.fetchall()
            return result
        except mp.Error as e:
            st.error(f"Execution Error: {e}")
            return None
        finally:
            con.close()
    return None

