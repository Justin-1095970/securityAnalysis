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

    def add_question(self, questiondict):
        try:
            questionid = questiondict["question_id"]
            question = questiondict["question"]
            answer = questiondict["answer"]
            subject = questiondict["vak"]
            level = questiondict["onderwijsniveau"]
            year = questiondict["leerjaar"]
            self.cursor.execute("INSERT INTO questions_unsorted (questions_id, question, answer, subject, level, year) VALUES (?,?,?,?,?,?) ON CONFLICT(questions_id) DO NOTHING;", (questionid, question, answer, subject, level, year) )
            self.con.commit()
            return True
        except sqlite3.Error as e:
            print(f"Error: {e}")
            return False



