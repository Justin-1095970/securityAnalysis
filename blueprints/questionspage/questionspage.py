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

@questions_page_bp.route('/import_questions', methods=['GET', 'POST'])
def import_questions():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page')) #bad practice. replace.

    questionModel = UnsortedQuestion()
    try:
        importfile = request.form.get('json-input')
        with open(importfile, 'r') as f:
            data = json.load(f)
        for question in data:
            if not questionModel.add_question(question):
                raise Exception(f'Error adding question {question}')
        print(f'Successfully added questions.')
        return redirect(url_for('questions_page.questions_page'))
    except Exception as e:
        print(f'Error importing questions: {e}')
        return redirect(url_for('questions_page.questions_page'))

