import oracledb

def get_connection():
    return oracledb.connect(
        user="system",
        password="Abhishek@12",
        dsn="localhost/XE"
    )
