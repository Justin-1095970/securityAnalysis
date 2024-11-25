from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
from models.register import *
import sqlite3

register_screen_bp = Blueprint('register_screen', __name__, template_folder='templates')

@register_screen_bp.route('/', methods=['GET', 'POST'])
def register_page():
    if request.method == "POST":
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if len(email) < 4:
            flash('Email must be at least 4 characters', category='error')
        elif len(username) < 2:
            flash('Username must be at least 2 characters', category='error')
        elif len(password) < 7:
            flash('Password must be at least 7 characters', category='error')
        else:
            flash('Account has been created!', category='success')


        register_task = Register()
        new_register = register_task.create_user(username, email, password)

        if new_register:
            return redirect('/loginscreen')


    return render_template("registerscreen.html")


