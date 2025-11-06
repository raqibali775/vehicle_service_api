import sqlite3

def get_db():
    conn = sqlite3.connect("service.db")
    conn.row_factory = sqlite3.Row
    return conn

conn = get_db()
conn.execute("""
CREATE TABLE IF NOT EXISTS SERVICES (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    car_model TEXT NOT NULL,
    service_date TEXT NOT NULL,
    cost REAL NOT NULL
)
""")

conn.commit()
conn.close()

def add_service(car_model:str, service_date:str, cost:float):
    conn = get_db()
    conn.execute(
        "INSERT INTO SERVICES (car_model, service_date, cost) VALUES (?, ?, ?)",
        (car_model, service_date, cost)
    )
    conn.commit()
    conn.close()
    return True

def get_all_services():
    conn = get_db()
    services = conn.execute("SELECT * FROM SERVICES").fetchall()
    conn.close()
    return [dict(row) for row in services]


def update_service(id:int, car_model:str, service_date:str, cost:float):
    conn = get_db()
    conn.execute(
        "UPDATE SERVICES SET car_model = ?, service_date = ?, cost = ? WHERE id = ?",
        (car_model, service_date, cost, id)
    )
    conn.commit()
    conn.close()
    return True

def delete_service(id:int):
    conn = get_db()
    conn.execute("DELETE FROM SERVICES WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return True