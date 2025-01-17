from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

users_screen_bp = Blueprint('users', __name__, template_folder='templates')
edit_users_screen_bp = Blueprint('edit_users', __name__, template_folder='templates')

def is_admin():
    return session.get('is_admin', False)

@users_screen_bp.route('/create', methods=['GET', 'POST'])
def create_user():
    if request.method == "POST":
        display_name = request.form.get('display_name')
        login = request.form.get('login')
        password = request.form.get('password')
        is_admin = 1 if 'is_admin' in request.form else 0

        if not (display_name and login and password):
            flash("All fields are required!", category='error')
            return redirect(url_for('users.create_user'))

        hashed_password = generate_password_hash(password, method='sha256')

        conn = sqlite3.connect('databases/database.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (display_name, login, password, is_admin) VALUES (?, ?, ?, ?)",
                       (display_name, login, hashed_password, is_admin))
        conn.commit()
        conn.close()

        flash("User created successfully!", category='success')
        return redirect(url_for('users.show_users'))

    return render_template("createuser.html")
