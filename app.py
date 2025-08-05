import streamlit as st
import mysql.connector
from mysql.connector import Error

# Establish MySQL connection function
def create_connection():
    connection = None
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="abhij2356",
            database="streamlitproject"
        )
    except Error as e:
        st.error(f"Error connecting to database: {e}")
    return connection

# Insert stock details into database function
def insert_stock(stock_name, buying_price, date_bought):
    connection = create_connection()
    if connection is None:
        return
    cursor = connection.cursor()
    try:
        query = "INSERT INTO stockdetails(stock_name, buying_price, date_bought) VALUES (%s, %s, %s)"
        cursor.execute(query, (stock_name, buying_price, date_bought))
        connection.commit()
        st.success("Stock details saved successfully!")
    except Error as e:
        st.error(f"Failed to insert data: {e}")
    finally:
        cursor.close()
        connection.close()


# Streamlit app interface
st.title("Add Stock to Portfolio :bar_chart:")

# Input fields (simple text and number inputs no complex UI)
stock_name = st.text_input("Enter Stock Name")
buying_price = st.number_input("Enter Buying Price", min_value=0.0, format="%.2f")
date_bought = st.date_input("Enter Date Bought")

if st.button("Save Stock"):
    if stock_name and buying_price and date_bought:
        insert_stock(stock_name, buying_price, date_bought)
    else:
        st.warning("Please enter all the details.")

    