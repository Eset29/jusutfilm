from flask import Flask, request, render_template, redirect, url_for, session, jsonify
import pyodbc
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Oturum yönetimi için gizli anahtar

# Veritabanı bağlantı bilgileri
server = 'DESKTOP-KBQK526\\SQLEXPRESS'
database = 'filmkitap'
username = 'sa'
password = '2'
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'
connection = pyodbc.connect(connection_string)
cursor = connection.cursor()

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()  # JSON verisini al
        email = data['email']
        first_name = data['first_name']
        last_name = data['last_name']
        password = data['password']
        confirm_password = data['confirm_password']

        # Şifre onayı kontrolü
        if password != confirm_password:
            return jsonify({"message": "Şifreler eşleşmiyor!"}), 400

        # Şifreyi hash'le
        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        try:
            # Kullanıcıyı veritabanına ekle
            cursor.execute("INSERT INTO Users (email, first_name, last_name, password) VALUES (?, ?, ?, ?)", 
                           (email, first_name, last_name, hashed_password))
            connection.commit()
            return jsonify({"message": "Kayıt başarılı!"}), 201  # Kayıt başarılı
        except Exception as e:
            return jsonify({"message": f"Kayıt sırasında bir hata oluştu: {str(e)}"}), 500

    return render_template('register.html')