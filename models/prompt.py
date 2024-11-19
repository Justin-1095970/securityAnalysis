from models.database import Database
import sqlite3

class Prompt:
    def __init__(self):
        database = Database('./databases/database.db')
        self.cursor, self.con = database.connect_db()

    def show_all_prompts(self):
        prompts = self.cursor.execute('SELECT * FROM prompts').fetchall()
        return prompts

    def show_prompt(self, id):
        prompt = self.cursor.execute('SELECT * FROM prompts WHERE id = ?', (id,)).fetchone()
        return prompt

    def debug_manual_insert(self, data):
        self.cursor.execute('INSERT INTO prompts (user_id, prompt) VALUES (?, ?)', data)
