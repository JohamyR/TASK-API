import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="taskdb",
        user="postgres",
        password="Hellopass",  
        port="5432",
        connect_timeout=5  
    )
    print("CONEXIÓN EXITOSA a taskdb")
    conn.close()
except Exception as e:
    print(f"ERROR: {e}")