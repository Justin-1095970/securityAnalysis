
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
        return prompt[0] if prompt else None

    def add_prompt(self, user_id, prompt, questions=0, accuracy=0):
        try:
            self.cursor.execute(
                'INSERT INTO prompts (user_id, prompt, questions_count, questions_correct) VALUES (?,?,?,?)',
                (user_id, prompt, questions, accuracy)
            )
            self.con.commit()
            return True
        except sqlite3.Error as e:
            print(f"An error has occurred: {e}")
            return False



    def is_admin(self, user_id):
        try:
            conn = sqlite3.connect('databases/database.db')
            cursor = conn.cursor()
            cursor.execute("SELECT is_admin FROM users WHERE user_id = ?", (user_id,))
            result = cursor.fetchone()
            conn.close()

            return result and result[0] == 1
        except Exception as e:
            print(f"Error checking admin status: {e}")
            return False

    def edit_prompt(self, id, new_prompt, user_id):
        try:
            role = self.cursor.execute('SELECT role FROM users WHERE user_id = ?', (user_id,)).fetchone()
            if role is None or role[0] != 'admin':
                print("Access denied: Only admins can edit prompts.")
                return False

            self.cursor.execute('UPDATE prompts SET prompt = ? WHERE prompts_id = ?', (new_prompt, id))
            self.con.commit()
            print(f"Successfully updated prompt with the ID of {id}")
            return True
        except sqlite3.Error as e:
            print(f"Couldn't update prompt. An error has occurred: {e}")
            return False

    def add_comment(self, prompt_id, content):
        try:
            self.cursor.execute('INSERT INTO comments (prompt_id, content) VALUES (?, ?)', (prompt_id, content))
            self.con.commit()
            print(f"Successfully added comment to prompt ID {prompt_id}")
            return True
        except sqlite3.Error as e:
            print(f"Couldn't add comment. An error has occurred: {e}")
            return False

    def get_comments(self, prompt_id):
        try:
            comments = self.cursor.execute('SELECT * FROM comments WHERE prompt_id = ?', (prompt_id,)).fetchall()
            return comments
        except sqlite3.Error as e:
            print(f"Couldn't get comments. An error has occurred: {e}")
            return None

    def remove_prompt(self, prompt_id):
        try:
            conn = sqlite3.connect('databases/database.db')
            cursor = conn.cursor()
            cursor.execute("DELETE FROM prompts WHERE prompt_id = ?", (prompt_id,))
            conn.commit()
            rows_deleted = cursor.rowcount
            conn.close()
            return rows_deleted > 0
        except Exception as e:
            print(f"Error deleting prompt: {e}")
            return False









