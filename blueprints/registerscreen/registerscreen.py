from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3

register_screen = Blueprint('register_screen', __name__, template_folder='templates')

@register_screen.route('/', methods=['GET', 'POST'])
def register_page():
    if request.method == "POST":
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        connection = sqlite3.connect('database.db')
        cur = connection.cursor()
        cur.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?) ")
        result = cur.fetchone()
        connection.close()


    return render_template("registerscreen.html")


