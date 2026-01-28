from flask import Flask, render_template, request, redirect, url_for
from models import db, Post

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create database tables
with app.app_context():
    db.create_all()

# HOME / INDEX PAGE
@app.route('/')
def index():
    posts = Post.query.all()
    return render_template('index.html', posts=posts)

# ADD POST
@app.route('/add', methods=['GET', 'POST'])
def add_post():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']

        new_post = Post(title=title, content=content)
        db.session.add(new_post)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add_post.html')

# EDIT POST
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_post(id):
    post = Post.query.get_or_404(id)

    if request.method == 'POST':
        post.title = request.form['title']
        post.content = request.form['content']
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('edit_post.html', post=post)

# DELETE POST
@app.route('/delete/<int:id>')
def delete_post(id):
    post = Post.query.get_or_404(id)
    db.session.delete(post)
    db.session.commit()

    return redirect(url_for('index'))

# ABOUT PAGE
@app.route('/about')
def about():
    return render_template('about.html')

# CONTACT PAGE
@app.route('/contact')
def contact():
    return render_template('contact.html')

# RUN APPLICATION
if __name__ == '__main__':
    app.run(debug=True)
