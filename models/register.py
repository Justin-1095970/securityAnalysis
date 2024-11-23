from models.database import Database

class Register():
    def __init__(self):
        database = Database('./databases/database.db')
        self.cursor, self.con = database.connect_db()

    def create_user(self, display_name, login, password):
        self.cursor.execute(
            "INSERT INTO userspage (display_name, login, password) VALUES (?, ?, ?)",
            (display_name, login, password))
        self.con.commit()
