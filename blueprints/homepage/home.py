from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3

home_screen_bp = Blueprint('home_screen', __name__, template_folder='templates')
#I will use the blueprint prefix '/home' when registering.

@home_screen_bp.route('/', methods=['GET', 'POST'])
def home_page():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))
    return render_template('homepage.html') #Bad practice. Replace with a seperate @login_required route after the initial one.