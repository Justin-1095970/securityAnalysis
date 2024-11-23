from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
from models.users import *
import sqlite3

users_screen_bp = Blueprint('users', __name__, template_folder='templates')

@users_screen_bp.route('/', methods=['GET', 'POST'])
def show_users():
    users_model = Users()
    all_users = users_model.show_users()
    return render_template("userspage.html", all_users=all_users)

