import mysql.connector as SQLC

# database configuration
def databaseConfig():
    db_config = SQLC.connect(
        host='localhost',
        user = 'root',
        password='mysql',
        database = 'ecommerce_db'
    )
    return db_config