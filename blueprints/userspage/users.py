from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

users_screen_bp = Blueprint('users', __name__, template_folder='templates')
edit_users_screen_bp = Blueprint('edit_users', __name__, template_folder='templates')

def is_admin():
    return session.get('is_admin', False)

@users_screen_bp.route('/', methods=['GET'])
def show_users():
    conn = sqlite3.connect('databases/database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT display_name, login, is_admin FROM users")
    all_users = cursor.fetchall()
    conn.close()

    return render_template("userspage.html", users=all_users)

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

        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        try:
            conn = sqlite3.connect('databases/database.db')
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (display_name, login, password, is_admin) VALUES (?, ?, ?, ?)",
                           (display_name, login, hashed_password, is_admin))
            conn.commit()
            conn.close()

            flash("User created successfully!", category='success')
            return redirect(url_for('users.show_users'))
        except sqlite3.Error as e:
            flash(f"Database error: {e}", category='error')
            return redirect(url_for('users.create_user'))
        except Exception as e:
            flash(f"An error occurred: {e}", category='error')
            return redirect(url_for('users.create_user'))

    return render_template("createuser.html")


@edit_users_screen_bp.route('/<user_id>', methods=['GET', 'POST'])
def edit_users(user_id):
    print(f"Received user_id: {user_id}")
    conn = sqlite3.connect('databases/database.db')
    cursor = conn.cursor()

    if request.method == "POST":
        display_name = request.form.get('display_name')
        login = request.form.get('login')
        new_password = request.form.get("password")
        is_admin = 1 if 'is_admin' in request.form else 0

        if new_password:
            hashed_password = generate_password_hash(new_password, method='sha256')
            cursor.execute("UPDATE users SET display_name = ?, login = ?, password = ?, is_admin = ? WHERE user_id = ?",
                           (display_name, login, hashed_password, is_admin, user_id))
        else:
            cursor.execute("UPDATE users SET display_name = ?, login = ?, is_admin = ? WHERE user_id = ?",
                            (display_name, login, is_admin, user_id))

        conn.commit()
        conn.close()

        flash("User updated successfully!", category='success')
        return redirect(url_for('users.show_users'))

    cursor.execute("SELECT display_name, login, is_admin FROM users WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    print(f"got: {user}")
    return render_template("edituser.html", user=user, user_id=user_id)
