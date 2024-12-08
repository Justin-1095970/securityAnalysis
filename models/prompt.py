from click import prompt

from blueprints.promptmanager.promptmanager import add_prompt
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
        return prompt[0]

    def add_prompt(self, userid, prompt, questions=0, accuracy=0):
        try:
            self.cursor.execute('INSERT INTO prompts (user_id, prompt, questions_count, questions_correct) VALUES (?,?,?,?)', (userid, prompt, questions, accuracy))
            self.con.commit()
            return True
        except sqlite3.Error as e:
            print(f"An Error has occurred: {e}")
            return False

    def  is_admin(self, user_id):
        try:
            roles = self.cursor.execute('SELECT * FROM roles WHERE user_id = ?', (user_id,)).fetchall()
            return roles [1] == 'admin'
        except sqlite3.Error as e:
            print(f"Couldn't get role. An Error has occurred: {e}")
            return False

    def remove_prompt(self, id):
        try:
            self.cursor.execute('DELETE FROM prompts WHERE prompts_id = ?', (id,))
            self.con.commit()
            print(f"Succesfully deleted prompt with the ID of {id}")
            return True
        except sqlite3.Error as e:
            print(f"Couldn't delete prompt. An Error has occurred: {e}")
            return False

    def edit_prompt (self,id):
        try:
            role = self.cursor.excecute('Update prompts SET prompt= ? where prompts_id = ?', (add_prompt,id))
            if role = none or role = [0] !='admin':
                print(f"Acces denied, only admins can edit prompts.")
                return False
            try:
                self.cursor.execute('UPDATE prompts SET prompt = ? WHERE prompts_id = ?', (add_prompt, id))
                self.con.commit()
                print(f"Succesfully updated prompt with the ID of {id}")
                return True
            except sqlite3.Error as e:
                print(f"Couldn't update prompt. An Error has occurred: {e}")
                return False





    def add_comment (self, comment_id, content):
        try:
            self.cursor.execute('INSERT INTO comments (prompt_id, content) values (?,?)', (comment_id, content))
            self.con.commit()
            print(f"Succesfully added comment with the ID of {comment_id}")
            return True
        except sqlite3.Error as e:
            print(f"Couldn't add comment. An Error has occurred: {e}")
            return False

    def get_comment(self, comment_id):
        try:
            comments = self.cursor.execute('SELECT * FROM comments WHERE comment_id = ?', (comment_id,)).fetchall()
            return comments
        except sqlite3.Error as e:
            print(f"Couldn't get comment. An Error has occurred: {e}")
            return None











