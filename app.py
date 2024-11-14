import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'secretzzzz'
@app.route('/', methods=['GET', 'POST'])
def login_page():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        #The following is supposed to: open the database, create a cursor (don't fully understand those yet), extract the password from the username and close.
        connection = sqlite3.connect('databases/database.db')
        cur = connection.cursor()
        cur.execute("SELECT user_id, password FROM users WHERE login = ?", (username,))
        result = cur.fetchone()
        connection.close()

        #Hopefully I should have the password and user id saved in result. Is the sql query correct? NOTE: In the future password should be hashed or something
        if result is None or password != result[1]:
            error = 'Invalid username or password. Please check your credentials and try again.'
        else:
            session['user'] = result[0] #Save the user ID as the current session.
            return redirect(url_for('home_page'))

    return render_template('loginscreen.html', error=error)


@app.route('/home')
def home_page():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template('homepage.html')

@app.route('/')


app.run(debug=True)
