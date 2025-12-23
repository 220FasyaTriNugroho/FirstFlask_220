from flask import Flask
from flask import render_template
from flask import request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # Mengambil data dari TextField
    nama = request.form.get('input_teks')
    hasil = f"Thank you, {nama}! Your Data has been sent!!"
    
    return render_template('index.html', pesan=hasil)

if __name__ == '__main__':
    app.run(debug=True)