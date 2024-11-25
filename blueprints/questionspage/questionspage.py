from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3
from models.question import UnsortedQuestion

questions_page_bp = Blueprint('questions_page', __name__, template_folder='templates')
# I will import this with the suffix '/questions'.

@questions_page_bp.route('/', methods=['GET', 'POST'])
def questions_page():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page')) #Bad practice. Replace with a seperate @login_required route after the initial one.

    questionModel = UnsortedQuestion()
    all_questions = questionModel.show_all_questions()

    return render_template('questionpage.html', all_questions=all_questions)

