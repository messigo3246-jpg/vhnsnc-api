import pymysql

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="vhnsnc_app",
        cursorclass=pymysql.cursors.DictCursor
    )
