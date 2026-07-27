import os
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'silat_akademie_secret_key'

UPLOAD_FOLDER = os.path.join('static', 'images')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/gallery')
def gallery():
    # Automatski čita slike iz static/images foldera
    images_path = os.path.join(app.root_path, 'static', 'images')
    all_files = os.listdir(images_path)
    # Filtriramo samo slike (izbjegavamo logo i bg ako ne želimo, ili prikazujemo sve regularne slike)
    image_files = [f for f in all_files if allowed_file(f)]
    return render_template('gallery.html', images=image_files)

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/admin', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        password = request.form.get('password')
        if password == '123456':
            session['admin_logged'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('admin_login.html', error='Falsches Passwort!')
    return render_template('admin_login.html')

@app.route('/admin/dashboard', methods=['GET', 'POST'])
def admin_dashboard():
    if not session.get('admin_logged'):
        return redirect(url_for('admin_login'))
    
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        file = request.files['file']
        if file.filename == '':
            return redirect(request.url)
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            return redirect(url_for('admin_dashboard'))
            
    return render_template('admin_dashboard.html')

@app.route('/admin/logout')
def logout():
    session.pop('admin_logged', None)
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)