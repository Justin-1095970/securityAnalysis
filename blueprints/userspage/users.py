from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
from models.users import *
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

users_screen_bp = Blueprint('users', __name__, template_folder='templates')
edit_users_screen_bp = Blueprint('edit_users', __name__, template_folder='templates')


@users_screen_bp.route('/', methods=['GET', 'POST'])
def show_users():
    conn = sqlite3.connect('databases/database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT display_name, login, is_admin FROM users")
    all_users = cursor.fetchall()
    conn.close()

    return render_template("userspage.html", users=all_users)


@edit_users_screen_bp.route('/<user_id>', methods=['GET', 'POST'])
def edit_users(user_id):
    conn = sqlite3.connect('databases/database.db')
    cursor = conn.cursor()

    if request.method == "POST":
        display_name = request.form.get('display_name')
        login = request.form.get('login')
        new_password = request.form.get("password")
        is_admin = 1 if 'is_admin' in request.form else 0
        print(f"got it")

        if new_password:
            hashed_password = generate_password_hash(new_password, method='sha256')
            cursor.execute("UPDATE users SET display_name = ?, login = ?, password = ?, is_admin = ? WHERE user_id = ?",
                           (display_name, login, hashed_password, is_admin, user_id))
        else:
            (cursor.execute("UPDATE users SET display_name = ?, login = ?, is_admin = ? WHERE user_id = ?",
                            (display_name, login, is_admin, user_id)))

        conn.commit()
        conn.close()

        flash("User updated successfully!", category='success')
        return redirect(url_for('users.show_users'))

    cursor.execute("SELECT display_name, login, is_admin FROM users WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    print(f"got: {user}")
    return render_template("edituser.html", user=user, user_id=user_id )
