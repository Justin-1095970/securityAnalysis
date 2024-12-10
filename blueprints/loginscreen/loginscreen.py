from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3

login_screen_bp = Blueprint('login_screen', __name__, template_folder='templates')
#I will use the blueprint prefix '/login' when registering.

@login_screen_bp.route('/', methods=['GET', 'POST'])
def login_page():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        #The following is supposed to: open the database, create a cursor (don't fully understand those yet), extract the password from the username and close.
        connection = sqlite3.connect('databases/database.db')
        cur = connection.cursor()
        cur.execute("SELECT user_id, password FROM userspage WHERE login = ?", (username,))
        result = cur.fetchone()
        connection.close()

        #Hopefully I should have the password and user id saved in result. Is the sql query correct? NOTE: In the future password should be hashed or something
        if result is None or password != result[1]:
            error = 'Invalid username or password. Please check your credentials and try again.'
        else:
            session.permanent=True # Bepalen of je permanente of sessie cookies wil hebben
            session['user'] = result[0] #Save the user ID as the current session.
            print("Session zou gezet moeten zijn")
            return redirect(url_for('home_screen.home_page'))

    return render_template('loginscreen.html', error=error)
