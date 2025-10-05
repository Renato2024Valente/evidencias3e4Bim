from flask import Flask, render_template, request, redirect, url_for
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html', title="Galeria Bicudo 2025 — Evidências e Protagonismo")

@app.route('/galeria')
def galeria():
    # Lista simples de imagens já enviadas localmente
    local_images = sorted([f for f in os.listdir(app.config['UPLOAD_FOLDER']) if f.lower().endswith(('.png','.jpg','.jpeg','.gif','.webp'))])
    return render_template('galeria.html', local_images=local_images)

@app.route('/upload', methods=['POST'])
def upload():
    f = request.files.get('file')
    if f and f.filename:
        filename = secure_filename(f.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        f.save(save_path)
    return redirect(url_for('galeria'))

@app.route('/curriculo')
def curriculo():
    return render_template('curriculo.html')

@app.route('/contato')
def contato():
    return render_template('contato.html')

@app.route('/evidencias')
def evidencias():
    return render_template('evidencias.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
