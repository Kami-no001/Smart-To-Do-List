"""
Routes and views for the flask application.
"""

from datetime import datetime
from flask import render_template, request, redirect, url_for
from Smart_To_Do_List import app 
# This is our temporary database
tasks_list = []

@app.route('/')
@app.route('/home')
def home():
    """Renders the home page."""
    return render_template(
        'index.html',
        title='Home Page',
        all_tasks=tasks_list  # We are sending the list to the HTML
    )

@app.route('/contact')
def contact():
    """Renders the contact page."""
    return render_template(
        'contact.html',
        title='Contact',
        year=datetime.now().year,
        message='Your contact page.'
    )

@app.route('/about')
def about():
    """Renders the about page."""
    return render_template(
        'about.html',
        title='About',
        year=datetime.now().year,
        message='Your application description page.'
    )
@app.route('/add', methods=['POST'])
def add():
    # 1. Grab the text from the input using the 'name' we set earlier
    task = request.form.get('new_task')
    
    # 2. If the user actually typed something, add it to our list
    if task:
        tasks_list.append(task)
    
    # 3. Tell the browser to go back to the home page
    return redirect(url_for('home'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    # Remove the task from the list using its index number
    if 0 <= task_id < len(tasks_list):
        tasks_list.pop(task_id)
    return redirect(url_for('home'))
