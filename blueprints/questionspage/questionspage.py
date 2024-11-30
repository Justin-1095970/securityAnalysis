from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3
from models.question import UnsortedQuestion
import json

questions_page_bp = Blueprint('questions_page', __name__, template_folder='templates')
# I will import this with the suffix '/questions'.

@questions_page_bp.route('/', methods=['GET', 'POST'])
def questions_page():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page')) #Bad practice. Replace with a seperate @login_required route after the initial one.

    questionModel = UnsortedQuestion()
    all_questions = questionModel.show_all_questions()

    importfile = request.files['json-upload']

    return render_template('questionpage.html', all_questions=all_questions)




@questions_page_bp.route('/delete_question', methods=['GET', 'POST'])
def delete_question():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page')) #Bad practice. Replace.

    questionModel = UnsortedQuestion()
    try:
        questionModel.delete_question(id)
        print(f'Successfully deleted question {id}')
        return redirect(url_for('questions_page.questions_page'))
    except sqlite3.Error as e:
        print(f'Error deleting question: {e}')




