import sqlite3
from flask import Flask, render_template, request, jsonify, Blueprint
import json
import os

toetsvragen_screen_bp = Blueprint('toetsvragen_screen', __name__, template_folder='templates')

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'questions_extract.json')

def load_questions():
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

@toetsvragen_screen_bp.route('/', methods=['GET', 'POST'])
def questions():
    vak_filter = request.args.get('vak', None)
    taxonomy_filter = request.args.get('taxonomy', None)
    page = int(request.args.get('page', 1))
    per_page = 10

    questions = load_questions()

    if vak_filter:
        questions = [q for q in questions if q['vak'].lower() == vak_filter.lower()]

    start = page - 1 * per_page
    end = start + per_page
    paginated_questions = questions[start:end]

    return render_template(
        'questions.html',
        questions=paginated_questions,
        page=page,
        vak_filter=vak_filter,
    )