from models.database import Database
import sqlite3

class User:
    def __init__(self):
        database = Database('./databases/database.db')
        self.cursor, self.con = database.connect_db()

    def get_username(self, userid):
        username = self.cursor.execute(f'SELECT login FROM users WHERE user_id={userid}').fetchone()
        return username[0]
