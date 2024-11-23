from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
from models.register import *
import sqlite3

register_screen_bp = Blueprint('register_screen', __name__, template_folder='templates')

@register_screen_bp.route('/', methods=['GET', 'POST'])
def register_page():
    if request.method == "POST":
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        register_task = Register()
        new_register = register_task.create_user(username, email, password)

        if new_register:
            return redirect('/loginscreen')


    return render_template("registerscreen.html")


