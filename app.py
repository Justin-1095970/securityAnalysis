import sqlite3
import flask

app = flask.Flask(__name__)

@app.route('/')
def login_page():
    return flask.render_template('loginscreen.html')

@app.route('/home')
def homepage():
    return flask.render_template('homepage.html')

app.run(debug=True)
