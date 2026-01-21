// Sekmeleri gösterme fonksiyonu
function showTab(tabId) {
    const tabs = document.querySelectorAll('.tab');
    tabs.forEach(tab => {
        tab.classList.remove('active');
    });
    document.getElementById(tabId).classList.add('active');
}

// Öneri ekleme formu işleme
document.getElementById('recommendationForm').addEventListener('submit', function (event) {
    event.preventDefault();
    const title = document.getElementById('title').value;
    const type = document.getElementById('type').value;

    fetch('http://127.0.0.1:5000/api/recommendations', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ title, type }),
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Öneri eklenirken bir hata oluştu.');
            }
            return response.json();
        })
        .then(data => {
            alert(data.message);
            loadRecommendations();
        })
        .catch(error => console.error('Hata:', error));
});

// Önerileri yükleme fonksiyonu
function loadRecommendations() {
    fetch('http://127.0.0.1:5000/api/recommendations')
        .then(response => response.json())
        .then(data => {
            const recommendationsList = document.getElementById('recommendations');
            recommendationsList.innerHTML = '';
            data.forEach(item => {
                const li = document.createElement('li');
                li.textContent = `${item.title} (${item.type === 'movie' ? 'Film' : 'Kitap'})`;

                const deleteButton = document.createElement('button');
                deleteButton.textContent = 'Sil';
                deleteButton.classList.add('delete-button');
                deleteButton.onclick = () => deleteRecommendation(item.id);

                const updateButton = document.createElement('button');
                updateButton.textContent = 'Güncelle';
                updateButton.classList.add('update-button');
                updateButton.onclick = () => updateRecommendation(item.id, item.title, item.type);

                li.appendChild(deleteButton);
                li.appendChild(updateButton);
                recommendationsList.appendChild(li);
            });
        })
        .catch(error => console.error('Hata:', error));
}

// Öneri silme fonksiyonu
function deleteRecommendation(id) {
    fetch(`http://127.0.0.1:5000/api/recommendations/${id}`, { method: 'DELETE' })
        .then(response => response.json())
        .then(data => {
            alert(data.message);
            loadRecommendations();
        })
        .catch(error => console.error('Hata:', error));
}

// Öneri güncelleme fonksiyonu
function updateRecommendation(id, currentTitle, currentType) {
    const newTitle = prompt('Yeni başlık:', currentTitle);
    const newType = prompt('Yeni tür (movie/book):', currentType);

    if (newTitle && newType) {
        fetch(`http://127.0.0.1:5000/api/recommendations/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: newTitle, type: newType }),
        })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                loadRecommendations();
            })
            .catch(error => console.error('Hata:', error));
    }
}

// Kayıt formunu işleme
document.getElementById('registerForm').addEventListener('submit', function (event) {
    event.preventDefault();
    const email = document.getElementById('email').value;
    const firstName = document.getElementById('first_name').value;
    const lastName = document.getElementById('last_name').value;
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirm_password').value;

    if (password !== confirmPassword) {
        alert('Şifreler eşleşmiyor!');
        return;
    }

    fetch('http://127.0.0.1:5000/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, first_name: firstName, last_name: lastName, password }),
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Kayıt sırasında bir hata oluştu.');
            }
            return response.json();
        })
        .then(data => {
            alert(data.message || 'Kayıt başarılı!');
            showTab('loginTab');
        })
        .catch(error => console.error('Hata:', error));
});

// Giriş formunu işleme
document.getElementById('loginForm').addEventListener('submit', function (event) {
    event.preventDefault();
    const email = document.getElementById('login_email').value;
    const password = document.getElementById('login_password').value;

    fetch('http://127.0.0.1:5000/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password }),
    })
        .then(response => {
            if (!response.ok) {
                throw new Error('Giriş sırasında bir hata oluştu.');
            }
            return response.json();
        })
        .then(data => {
            alert(data.message || 'Giriş başarılı!');
            window.location.href = '/';
        })
        .catch(error => console.error('Hata:', error));
});
// Kullanıcı profilini yükleme fonksiyonu
function loadUserProfile() {
    fetch('http://127.0.0.1:5000/api/user')
        .then(response => response.json())
        .then(data => {
            const userProfile = document.querySelector('.user-profile');
            if (data.is_authenticated) {
                userProfile.innerHTML = `
                    <i class="bi bi-person-circle"></i>
                    <div class="profile">
                        <span class="username">${data.username}</span>
                        <a href="/logout" class="logout-button">Çıkış Yap</a>
                    </div>
                `;
            } else {
                userProfile.innerHTML = `
                    <a href="/login" class="login-button">Giriş Yap</a>
                `;
            }
        })
        .catch(error => console.error('Hata:', error));
}

// Sayfa yüklendiğinde kullanıcı profilini yükle
document.addEventListener('DOMContentLoaded', () => {
    loadUserProfile();
    loadRecommendations();
});


// Sayfa yüklendiğinde önerileri yükle
document.addEventListener('DOMContentLoaded', loadRecommendations);

function goToProfile() {
    window.location.href = "{{ url_for('profile') }}";
}






