from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.get('/')
def index():
    return render_template('index.html')


@app.get('/health')
def health():
    return jsonify(status='ok', service='practica-final-devops', version='1.0.0')
