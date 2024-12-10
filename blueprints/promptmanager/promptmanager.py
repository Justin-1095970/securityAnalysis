from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3
from models.prompt import Prompt
from models.user import User

prompt_screen_bp = Blueprint('prompt_screen', __name__, template_folder='templates')
#I will use the blueprint prefix '/prompts' when registering.

@prompt_screen_bp.route('/', methods=['GET', 'POST'])
def prompt_screen():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))
    promptModel = Prompt()
    all_prompts = promptModel.show_all_prompts()

    return render_template('promptmanager.html', all_prompts=all_prompts)

@prompt_screen_bp.route('/add_prompt', methods=['GET', 'POST'])
def add_prompt():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))
    new_prompt = request.form.get('prompt')
    promptModel = Prompt()
    userModel = User()
    username = userModel.get_username(session['user'])
    print(username, new_prompt)
    promptModel.add_prompt(username, new_prompt)
    return redirect(url_for('prompt_screen.prompt_screen'))

@prompt_screen_bp.route('/delete_prompt', methods=['GET', 'POST'])
def delete_prompt():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))
    prompt_id = request.form.get('prompt_id')

    promptModel = Prompt()
    if promptModel.remove_prompt(prompt_id):
        return redirect(url_for('prompt_screen.prompt_screen'))
    else:
        return redirect(url_for('prompt_screen.prompt_screen')) #And give an error message

    user_id = session['user']

    promptModel = Prompt()

    if promptModel.is_admin(user_id):
        if promptModel.remove_prompt(prompt_id):
            return redirect(url_for('prompt_screen.prompt_screen'))
        else:
            return redirect(url_for('prompt_screen.prompt_screen'))
    else:
        return redirect(url_for('prompt_screen.prompt_screen'))




