import MySQLdb
def conn():
    return MySQLdb.connect(
        user= 'root', 
        passwd= 'admin123', 
        host= '127.0.0.1', 
        port= 3306
    )