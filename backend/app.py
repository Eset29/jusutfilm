from tokenize import Comment
from flask import render_template, jsonify
from flask import Flask, jsonify, render_template, request, redirect, url_for, session, flash
from flask_login import LoginManager, login_user, login_required, current_user, logout_user, UserMixin
import pyodbc
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Flask-Login yapılandırması
login_manager = LoginManager()
login_manager.init_app(app)

# MSSQL veritabanı bağlantı bilgileri
server = 'DESKTOP-KBQK526\\SQLEXPRESS'
database = 'filmkitap'
username = 'sa'
password = '2'
connection_string = f'DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={server};DATABASE={database};UID={username};PWD={password}'

# User sınıfı, Flask-Login için gerekli
class User(UserMixin):
    def __init__(self, id, username, email=None, first_name=None, last_name=None):
        self.id = id
        self.username = username
        self.email = email
        self.first_name = first_name
        self.last_name = last_name
        

# User yükleme fonksiyonu
# User yükleme fonksiyonu
@login_manager.user_loader
def load_user(user_id):
    
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT user_id, username, email, first_name, last_name FROM Users WHERE user_id = ?', (user_id,))
        user = cursor.fetchone()
    if user:
        return User(id=user[0], username=user[1], email=user[2], first_name=user[3], last_name=user[4])
    return None
    


@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('home'))  # Giriş yapmış kullanıcıyı home sayfasına yönlendir
    return render_template('kaydyok.html')  # Giriş yapmamış kullanıcıyı kaydyok sayfasına yönlendir

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            flash('Şifreler eşleşmiyor!')
            return redirect(url_for('register'))

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        with pyodbc.connect(connection_string) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Users WHERE email = ? OR username = ?', (email, username))
            account = cursor.fetchone()

            if account:
                flash('E-posta veya kullanıcı adı zaten mevcut!')
            else:
                cursor.execute('INSERT INTO Users (username, first_name, last_name, email, password) VALUES (?, ?, ?, ?, ?)', 
                               (username, first_name, last_name, email, hashed_password))
                conn.commit()
                flash('Kayıt başarılı! Giriş yapabilirsiniz.')
                return redirect(url_for('login'))

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        hashed_password = hashlib.sha256(password.encode()).hexdigest()

        with pyodbc.connect(connection_string) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Users WHERE email = ? AND password = ?', (email, hashed_password))
            account = cursor.fetchone()

            if account:
                user = User(id=account[0], username=account[1])
                login_user(user)  # Kullanıcıyı giriş yap
                session['username'] = account[1]  # Kullanıcı adı session'a kaydediliyor
                return redirect(url_for('home'))  # Giriş başarılıysa home sayfasına yönlendir
            else:
                flash('E-posta veya şifre hatalı!')

    return render_template('login.html')

@app.route('/home')
@login_required  # Giriş yapmadan erişilemez
def home():
    return render_template('index.html', current_user=current_user)  # Giriş yapmış kullanıcıyı index sayfasına yönlendir

@app.route('/logout')
def logout():
    logout_user()  # Kullanıcıyı çıkış yap
    flash('Çıkış yaptınız!')
    return redirect(url_for('index'))  # Çıkış sonrası index sayfasına yönlendir

@app.route('/image/<int:image_id>', methods=['GET', 'POST'])
def image_page(image_id):
    # Resim verilerini alma
    images = {
    1: {'title': 'The Wolverine', 'description': 'Wolverine comes to Japan to meet an old friend whose life he saved years ago, and gets embroiled in a conspiracy involving yakuza and mutants.', 'image_path': 'images/images1.jpg', 'imdb_url': 'https://www.imdb.com/title/tt1430132/?ref_=ext_shr_lnk'},
    2: {'title': 'The Martian', 'description': 'An astronaut becomes stranded on Mars after his team assumes him dead and must rely on his ingenuity to survive and signal Earth for a potential rescue.', 'image_path': 'images/images2.jpg', 'imdb_url': 'https://www.imdb.com/title/tt3659388/?ref_=ext_shr_lnk'},
    3: {'title': 'Inception', 'description': 'A skilled thief, who steals secrets from the subconscious during the dream state, is given a chance to have his criminal history erased in exchange for planting an idea into someone\'s mind.', 'image_path': 'images/images3.jpg', 'imdb_url': 'https://www.imdb.com/title/tt1375666/?ref_=ext_shr_lnk'},
    4: {'title': 'Forrest Gump', 'description': 'The life journey of Forrest Gump, a man with a low IQ but a big heart, as he becomes a part of major historical events while searching for his one true love.', 'image_path': 'images/images4.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0109830/?ref_=ext_shr_lnk'},
    5: {'title': 'The Notebook', 'description': 'A heartwarming tale of an enduring love story, told through the pages of an elderly man\'s notebook as he reads to a fellow nursing home resident.', 'image_path': 'images/images5.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0332280/?ref_=ext_shr_lnk'},
    6: {'title': 'Superbad', 'description': 'Two high school friends set out on a chaotic and hilarious journey to make the most of their final days before graduation and impress their crushes.', 'image_path': 'images/images6.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0829482/?ref_=ext_shr_lnk'},
    7: {'title': 'The Shining', 'description': 'A man takes his family to an isolated hotel where his descent into madness leads to terrifying consequences.', 'image_path': 'images/images7.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0081505/?ref_=ext_shr_lnk'},
    8: {'title': 'Spider-Man: Into the Spider-Verse', 'description': 'Teenager Miles Morales becomes Spider-Man of his reality, crossing paths with counterparts from other dimensions to save the multiverse.', 'image_path': 'images/images8.jpg', 'imdb_url': 'https://www.imdb.com/title/tt4633694/?ref_=ext_shr_lnk'},
    9: {'title': 'The Shawshank Redemption', 'description': 'Wrongly accused of murder, Andy Dufresne finds hope and friendship in prison as he plans his eventual escape.', 'image_path': 'images/images9.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0111161/?ref_=ext_shr_lnk'},
    10: {'title': 'Fight Club', 'description': 'An insomniac office worker and a charismatic soap maker form an underground fight club that evolves into something much more.', 'image_path': 'images/images10.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0137523/?ref_=ext_shr_lnk'},
    11: {'title': 'The Dark Knight', 'description': 'Batman faces his greatest psychological and physical challenge yet as he battles the Joker, a criminal mastermind who aims to plunge Gotham into anarchy.', 'image_path': 'images/images11.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0468569/?ref_=ext_shr_lnk'},
    12: {'title': 'Dumb and Dumber To', 'description': 'Two dim-witted friends embark on another hilarious road trip to locate a long-lost daughter.', 'image_path': 'images/images12.jpg', 'imdb_url': 'https://www.imdb.com/title/tt2096672/?ref_=ext_shr_lnk'},
    13: {'title': 'Gladiator', 'description': 'A betrayed Roman general seeks vengeance against the corrupt emperor who murdered his family and sent him into slavery.', 'image_path': 'images/images13.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0172495/?ref_=ext_shr_lnk'},
    14: {'title': 'Eternal Sunshine', 'description': 'After a painful breakup, a couple undergoes a medical procedure to erase memories of their relationship but rediscover each other in unexpected ways.', 'image_path': 'images/images14.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0338013/?ref_=ext_shr_lnk'},
    15: {'title': 'The Matrix', 'description': 'A computer hacker discovers the shocking truth about his reality and his role in a war against its controllers.', 'image_path': 'images/images15.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0133093/?ref_=ext_shr_lnk'},
    16: {'title': 'Blade Runner 2049', 'description': 'A young blade runner unearths a long-buried secret that could plunge what\'s left of society into chaos.', 'image_path': 'images/images16.jpg', 'imdb_url': 'https://www.imdb.com/title/tt1856101/?ref_=ext_shr_lnk'},
    17: {'title': 'Interstellar', 'description': 'A team of explorers travels through a wormhole in space to ensure humanity\'s survival.', 'image_path': 'images/images17.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0816692/?ref_=ext_shr_lnk'},
    18: {'title': 'Hereditary', 'description': 'A family discovers dark secrets about their ancestry as they face increasingly disturbing events.', 'image_path': 'images/images18.jpg', 'imdb_url': 'https://www.imdb.com/title/tt7784604/?ref_=ext_shr_lnk'},
    19: {'title': 'A Quiet Place', 'description': 'In a post-apocalyptic world, a family must remain silent to avoid being hunted by mysterious creatures that track sound.', 'image_path': 'images/images19.jpg', 'imdb_url': 'https://www.imdb.com/title/tt6644200/?ref_=ext_shr_lnk'},
    20: {'title': 'Coco', 'description': 'A young musician embarks on a journey through the Land of the Dead to uncover his family\'s history and follow his dreams.', 'image_path': 'images/images20.jpg', 'imdb_url': 'https://www.imdb.com/title/tt2380307/?ref_=ext_shr_lnk'},
    21: {'title': 'Spirited Away', 'description': 'A young girl becomes trapped in a mysterious and magical world of spirits and must find a way to free herself and her parents.', 'image_path': 'images/images21.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0245429/?ref_=ext_shr_lnk'},
    22: {'title': 'A Beautiful Mind', 'description': 'The story of a brilliant but asocial mathematician who struggles with schizophrenia while making groundbreaking discoveries in his field.', 'image_path': 'images/images22.jpg', 'imdb_url': 'https://www.imdb.com/title/tt0268978/?ref_=ext_shr_lnk'},
    23: {'title': 'Mad Max: Fury Road', 'description': 'In a post-apocalyptic wasteland, a warrior teams up with a group of rebels to overthrow a tyrannical warlord.', 'image_path': 'images/images23.jpg', 'imdb_url': 'https://www.imdb.com/title/tt1392190/?ref_=ext_shr_lnk'},
    24: {'title': 'The Hangover', 'description': 'Three friends retrace their steps after a wild night in Las Vegas to find their missing companion before his wedding.', 'image_path': 'images/images24.jpg', 'imdb_url': 'https://www.imdb.com/title/tt1119646/?ref_=ext_shr_lnk'},
    }
    image = images.get(image_id, None)

    if image is None:
        return "Resim bulunamadı", 404

    # Yorum ekleme işlemi
    if request.method == 'POST':
        comment = request.form['comment']
        username = session.get('username')
        

        # Veritabanına bağlan ve yorumu ekle
        with pyodbc.connect(connection_string) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO Comments (image_id, film_name, username, comment) VALUES (?, ?, ?, ?)', ((image_id, image['title'], username, comment)))
            conn.commit()

        flash('Yorum başarıyla eklendi!')
        return redirect(url_for('image_page', image_id=image_id))

    # Yorumları veritabanından al
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT username, created_at, film_name, comment FROM Comments WHERE image_id = ? ORDER BY created_at DESC', (image_id,))
        comments = cursor.fetchall()

        formatted_comments = [
        {
            'username': comment.username,
            'comment': comment.comment,
            'created_at': comment.created_at.strftime('%Y-%m-%d %H:%M:%S')  # Milisaniyeleri kaldırır
        }
        for comment in comments
    ]

    return render_template('image_page.html', image=image, comments=formatted_comments)






@app.route('/profile')
@login_required
def profile():
    # Yorumları veritabanından al
    with pyodbc.connect(connection_string) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT image_id, film_name, username, comment, created_at FROM Comments WHERE username = ? ORDER BY created_at DESC', (current_user.username,))
        user_comments = cursor.fetchall()

    # Tarih formatını düzenle
    formatted_comments = [
        {
            'image_id': comment.image_id,
            'film_name': comment.film_name,
            'username': comment.username,
            'comment': comment.comment,
            'created_at': comment.created_at.strftime('%Y-%m-%d %H:%M:%S')  # Milisaniyeleri kaldırır
        }
        for comment in user_comments
    ]

    return render_template(
        'profile.html', 
        user_comments=formatted_comments,
        current_user=current_user  # Gerekli kullanıcı bilgileri şablona gönderiliyor
    )


@app.route('/test-db')
def test_db():
    try:
        # Veritabanı bağlantısı kontrolü
        with pyodbc.connect(connection_string) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT 1')
            result = cursor.fetchone()
            return f"Veritabanı bağlantısı başarılı: {result}"
    except Exception as e:
        return f"Bağlantı hatası: {str(e)}"










if __name__ == '__main__':
    app.run(debug=True)
