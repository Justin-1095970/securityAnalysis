import sqlite3

from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash

register_screen_bp = Blueprint('register_screen', __name__, template_folder='templates')

@register_screen_bp.route('/', methods=['GET', 'POST'])
def register_page():
    if request.method == "POST":
        display_name = request.form.get('username')
        login = request.form.get('email')
        password = request.form.get('password')
        is_admin = request.form.get('is_admin')

        print(f"is admin : {is_admin}")

        is_admin = int(is_admin) if request.form.get('is_admin') else 0
        print(f"converted is admin value: {is_admin}")

        conn = sqlite3.connect('databases/database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM userspage WHERE login = ?", (login,))
        user = cursor.fetchone()

        if user:
            flash('Email already exists', category='error')
        if len(login) < 4:
            flash('Email must be at least 4 characters', category='error')
        elif len(display_name) < 2:
            flash('Username must be at least 2 characters', category='error')
        elif len(password) < 7:
            flash('Password must be at least 7 characters', category='error')
        else:
            hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
            cursor.execute("INSERT INTO userspage (login, password, display_name, is_admin) VALUES (?, ?, ?, ?)",
                              (login, hashed_password, display_name, is_admin))
            print(f"values: login={login}, password={hashed_password}, display_name={display_name}, is_admin={is_admin}")
            conn.commit()
            flash('Account has been created!', category='success')
            conn.close()


            return redirect(url_for('home_screen.home_page'))

        conn.close()

    return render_template("registerscreen.html")


