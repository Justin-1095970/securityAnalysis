from flask import Flask, Blueprint, render_template, request, redirect, url_for, session, flash
import sqlite3
from models.prompt import Prompt
from models.user import User

prompt_screen_bp = Blueprint('prompt_screen', __name__, template_folder='templates')

# I will use the blueprint prefix '/prompts' when registering.

@prompt_screen_bp.route('/', methods=['GET', 'POST'])
def prompt_screen():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))

    promptModel = Prompt()

    # Safely check if the current user is an admin and store in the session
    try:
        session['user_is_admin'] = promptModel.is_admin(session['user'])
    except Exception as e:
        print(f"Error checking admin status: {e}")
        session['user_is_admin'] = False  # Default to False if there’s any error

    all_prompts = promptModel.show_all_prompts()
    return render_template('promptmanager.html', all_prompts=all_prompts)

@prompt_screen_bp.route('/add_prompt', methods=['GET', 'POST'])
def add_prompt():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))

    new_prompt = request.form.get('prompt')
    if not new_prompt:
        flash("Prompt content cannot be empty.", "error")
        return redirect(url_for('prompt_screen.prompt_screen'))

    promptModel = Prompt()
    userModel = User()

    try:
        username = userModel.get_username(session['user'])
        print(username, new_prompt)

        if promptModel.add_prompt(username, new_prompt):
            flash("Prompt added successfully.", "success")
        else:
            flash("Failed to add the prompt. Please try again.", "error")
    except Exception as e:
        print(f"Error adding prompt: {e}")
        flash("An unexpected error occurred while adding the prompt.", "error")

    return redirect(url_for('prompt_screen.prompt_screen'))

@prompt_screen_bp.route('/delete_prompt', methods=['POST'])
def delete_prompt():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))

    prompt_id = request.form.get('prompt_id')
    if not prompt_id:
        flash("No prompt ID provided.", "error")
        return redirect(url_for('prompt_screen.prompt_screen'))

    user_id = session['user']
    promptModel = Prompt()

    try:
        # Check if the user is an admin
        if promptModel.is_admin(user_id):
            # Attempt to remove the prompt
            if promptModel.remove_prompt(prompt_id):
                flash("Prompt deleted successfully.", "success")
            else:
                flash("Failed to delete prompt. Please try again.", "error")
        else:
            flash("Access denied: Only admins can delete prompts.", "error")
    except Exception as e:
        print(f"Error during prompt deletion: {e}")
        flash("An unexpected error occurred while trying to delete the prompt.", "error")

    return redirect(url_for('prompt_screen.prompt_screen'))

@prompt_screen_bp.route('/edit_prompt', methods=['POST'])
def edit_prompt():
    if 'user' not in session:
        return redirect(url_for('login_screen.login_page'))

    prompt_id = request.form.get('prompt_id')
    new_prompt = request.form.get('prompt')

    if not prompt_id or not new_prompt:
        flash("No prompt ID or content provided.", "error")
        return redirect(url_for('prompt_screen.prompt_screen'))

    user_id = session['user']
    promptModel = Prompt()

    try:
        if promptModel.is_admin(user_id):
            if promptModel.edit_prompt(prompt_id, new_prompt, user_id):
                flash("Prompt updated successfully.", "success")
            else:
                flash("Failed to update the prompt. Please try again.", "error")
        else:
            flash("Access denied: Only admins can edit prompts.", "error")
    except Exception as e:
        print(f"Error during prompt editing: {e}")
        flash("An unexpected error occurred while trying to edit the prompt.", "error")

    return redirect(url_for('prompt_screen.prompt_screen'))


