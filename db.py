import sqlite3


class PDb:
    def __init__(self):
        self.conn = sqlite3.connect("DD.db")
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self.table()

    def table(self):
        self.cursor.execute("""
    CREATE TABLE IF NOT EXISTS list(
        id INTEGER  PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category TEXT,
        quantity INTEGER,
        bought INTEGER DEFAULT 0)
""")
        self.conn.commit()

    def get_all(self):
        self.cursor.execute("SELECT * FROM list")
        return self.cursor.fetchall()

    def add(self, name, category, quantity):
        self.cursor.execute("INSERT INTO list (name, category, quantity) VALUES(?,?,?)", (name, category, quantity))
        self.conn.commit()
    
    def delete(self, id):
        self.cursor.execute("DELETE FROM list WHERE id = ?", (id,))
        self.conn.commit()
    
    def bought(self, id):
        self.cursor.execute("SELECT bought FROM list WHERE id = ?", (id,))
        rws = self.cursor.fetchone()

        if rws:
            new_status = 1 if rws["bought"] == 0 else 0 
            self.cursor.execute("UPDATE list SET bought = ? WHERE id = ?", (new_status, id))
            self.conn.commit()