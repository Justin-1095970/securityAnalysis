from models.database import Database
import sqlite3

class UnsortedQuestion:
    def __init__(self):
        database = Database('./databases/database.db')
        self.cursor, self.con = database.connect_db()

    def show_question(self, id):
        question = self.cursor.execute('SELECT * FROM questions_unsorted WHERE id = ?', (id,)).fetchone()
        return question

    def show_all_questions(self):
        questions = self.cursor.execute('SELECT * FROM questions_unsorted').fetchall()
        return questions

    def import_json(self):
        pass

