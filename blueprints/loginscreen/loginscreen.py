from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import check_password_hash
import sqlite3

login_screen_bp = Blueprint('login_screen', __name__, template_folder='templates')

@login_screen_bp.route('/', methods=['GET', 'POST'])
def login_page():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # Connect to the database
        connection = sqlite3.connect('databases/database.db')
        cur = connection.cursor()
        cur.execute("SELECT user_id, password, is_admin FROM userspage WHERE login = ?", (username,))
        result = cur.fetchone()
        connection.close()

        # If result is None, user doesn't exist, or password is wrong
        if result is None:
            error = 'Invalid username or password. Please check your credentials and try again.'
        elif not check_password_hash(result[1], password):
                error = 'Invalid username or password. Please check your credentials and try again.'
        else:
            session.permanent = True
            session['user'] = result[0]  # Save the user ID
            session['is_admin'] = result[2]  # Store admin status in the session
            return redirect(url_for('home_screen.home_page'))  # Redirect to home page

    return render_template('loginscreen.html', error=error)
