import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session
from blueprints.loginscreen.loginscreen import login_screen_bp
from blueprints.homepage.home import home_screen_bp
from blueprints.promptmanager.promptmanager import prompt_screen_bp
from blueprints.registerscreen.registerscreen import register_screen_bp
from blueprints.userspage.users import users_screen_bp, edit_users_screen_bp
from blueprints.toetsvragen.toetsvragen import toetsvragen_screen_bp
from blueprints.questionspage.questionspage import questions_page_bp

app = Flask(__name__)
app.secret_key = 'secretzzzz' #obviously NOT secure, just for dev purposes!
app.register_blueprint(login_screen_bp, url_prefix='/login')
app.register_blueprint(home_screen_bp, url_prefix='/home')
app.register_blueprint(prompt_screen_bp, url_prefix='/prompts')
app.register_blueprint(register_screen_bp, url_prefix='/register')
app.register_blueprint(users_screen_bp, url_prefix='/users')
app.register_blueprint(edit_users_screen_bp, url_prefix='/edit')
app.register_blueprint(toetsvragen_screen_bp, url_prefix='/toetsvragen')
app.register_blueprint(questions_page_bp, url_prefix='/questions')
@app.route('/') #First page you land on. I want this to redirect to the start of the login blueprint, unless there is an active session saved. (sessions will be implemented later)
def index():
    if 'user' in session:
        return redirect(url_for('home_screen.home_page'))
    else: return redirect(url_for('login_screen.login_page'))


app.run(debug=True)
