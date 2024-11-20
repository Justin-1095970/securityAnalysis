from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3
from models.prompt import Prompt

prompt_screen_bp = Blueprint('prompt_screen', __name__, template_folder='templates')
#I will use the blueprint prefix '/prompts' when registering.

@prompt_screen_bp.route('/', methods=['GET', 'POST'])
def prompt_screen():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))
    promptModel = Prompt()
    promptModel.debug_manual_insert((1, 'Dit is een prompt.')) #debug.
    all_prompts = promptModel.show_all_prompts()
    print(all_prompts)


    return render_template('promptmanager.html', all_prompts=all_prompts)