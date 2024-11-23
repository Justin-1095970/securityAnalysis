from flask import Flask, Blueprint, render_template, request, redirect, url_for, session
import sqlite3

register_screen = Blueprint('register_screen', __name__, template_folder='templates')

@register_screen.route('/', methods=['GET', 'POST'])
def register_page():
    error = None
