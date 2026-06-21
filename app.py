from flask import Flask, render_template, request, redirect, url_for
from database import (
    init_db, get_all_entries, get_entry, add_entry, 
    update_entry, delete_entry, search_entries, get_last_week_entries
)

app = Flask(__name__)
init_db()

@app.route('/')
def index():
    entries = get_all_entries()
    return render_template('index.html', entries=entries)

@app.route('/entry/<int:entry_id>')
def detail(entry_id):
    entry = get_entry(entry_id)
    if entry is None:
        return "Запись не найдена", 404
    return render_template('detail.html', entry=entry)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        if title and content:
            add_entry(title, content)
            return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:entry_id>', methods=['GET', 'POST'])
def edit(entry_id):
    entry = get_entry(entry_id)
    if entry is None:
        return "Запись не найдена", 404
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        if title and content:
            update_entry(entry_id, title, content)
            return redirect(url_for('index'))
    return render_template('edit.html', entry=entry)

@app.route('/delete/<int:entry_id>', methods=['POST'])
def delete(entry_id):
    delete_entry(entry_id)
    return redirect(url_for('index'))

@app.route('/search')
def search():
    query = request.args.get('q', '')
    entries = search_entries(query) if query else get_all_entries()
    return render_template('index.html', entries=entries)

@app.route('/filter/week')
def filter_week():
    entries = get_last_week_entries()
    return render_template('index.html', entries=entries)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)