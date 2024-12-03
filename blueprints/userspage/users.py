from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
from models.users import *
import sqlite3

users_screen_bp = Blueprint('users', __name__, template_folder='templates')

@users_screen_bp.route('/', methods=['GET', 'POST'])
def show_users():
   conn = sqlite3.connect('databases/database.db')
   cursor = conn.cursor()
   cursor.execute("SELECT display_name, login, is_admin FROM users")
   all_users = cursor.fetchall()
   conn.close()

   return render_template("userspage.html", users=all_users)

def edit_users():

   return render_template("editusers.html")

