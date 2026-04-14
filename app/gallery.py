from fastapi import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATES_DIR = os.path.join(BASE_DIR, "app/templates")

os.makedirs(TEMPLATES_DIR, exist_ok=True)

templates = Jinja2Templates(directory=TEMPLATES_DIR)

HTML_TEMPLATE = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ArtSpace | Современная галерея</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Inter', sans-serif;
            background: #0a0a0a;
            color: #ffffff;
            overflow-x: hidden;
        }
        
        .animated-bg {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            z-index: -2;
            background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        }
        
        .animated-bg::before {
            content: '';
            position: absolute;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(100, 100, 255, 0.1) 1px, transparent 1px);
            background-size: 50px 50px;
            animation: moveDots 20s linear infinite;
        }
        
        @keyframes moveDots {
            0% { transform: translate(0, 0); }
            100% { transform: translate(50px, 50px); }
        }
        
        .navbar {
            position: fixed;
            top: 0;
            width: 100%;
            padding: 1.5rem 5%;
            background: rgba(10, 10, 10, 0.95);
            backdrop-filter: blur(20px);
            z-index: 1000;
            transition: all 0.3s ease;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .navbar.scrolled {
            padding: 1rem 5%;
            background: rgba(10, 10, 10, 0.98);
        }
        
        .nav-container {
            max-width: 1400px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            background: linear-gradient(135deg, #fff, #667eea);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            letter-spacing: -0.02em;
        }
        
        .nav-links {
            display: flex;
            gap: 2rem;
            align-items: center;
        }
        
        .nav-link {
            color: #fff;
            text-decoration: none;
            font-weight: 500;
            transition: all 0.3s ease;
            cursor: pointer;
        }
        
        .nav-link:hover {
            color: #667eea;
        }
        
        .hero {
            height: 60vh;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        
        .hero-content {
            z-index: 1;
        }
        
        .hero-title {
            font-size: 4rem;
            font-weight: 800;
            margin-bottom: 1rem;
            background: linear-gradient(135deg, #fff, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            animation: fadeInUp 0.8s ease;
        }
        
        .hero-subtitle {
            font-size: 1.2rem;
            color: rgba(255, 255, 255, 0.7);
            margin-bottom: 2rem;
            animation: fadeInUp 0.8s ease 0.2s both;
        }
        
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(30px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .stats-section {
            padding: 4rem 5%;
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 2rem;
            margin-bottom: 4rem;
        }
        
        .stat-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2rem;
            text-align: center;
            border: 1px solid rgba(255, 255, 255, 0.1);
            transition: all 0.3s ease;
        }
        
        .stat-card:hover {
            transform: translateY(-5px);
            background: rgba(255, 255, 255, 0.08);
            border-color: rgba(102, 126, 234, 0.5);
        }
        
        .stat-icon {
            font-size: 2.5rem;
            color: #667eea;
            margin-bottom: 1rem;
        }
        
        .stat-number {
            font-size: 2.5rem;
            font-weight: 800;
            margin-bottom: 0.5rem;
        }
        
        .stat-label {
            color: rgba(255, 255, 255, 0.6);
            font-size: 0.9rem;
        }
        
        .gallery-section {
            padding: 2rem 5%;
            max-width: 1400px;
            margin: 0 auto;
        }
        
        .section-title {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 3rem;
            text-align: center;
            background: linear-gradient(135deg, #fff, #667eea);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .gallery-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 2rem;
        }
        
        .art-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            overflow: hidden;
            transition: all 0.4s ease;
            border: 1px solid rgba(255, 255, 255, 0.1);
            animation: fadeInUp 0.6s ease forwards;
            opacity: 0;
        }
        
        .art-card:hover {
            transform: translateY(-10px) scale(1.02);
            border-color: rgba(102, 126, 234, 0.5);
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
        }
        
        .card-image-wrapper {
            position: relative;
            overflow: hidden;
            height: 300px;
        }
        
        .card-image {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.6s ease;
        }
        
        .art-card:hover .card-image {
            transform: scale(1.1);
        }
        
        .card-overlay {
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(to top, rgba(0,0,0,0.8), transparent);
            opacity: 0;
            transition: opacity 0.3s ease;
            display: flex;
            align-items: flex-end;
            padding: 1.5rem;
        }
        
        .art-card:hover .card-overlay {
            opacity: 1;
        }
        
        .card-content {
            padding: 1.5rem;
        }
        
        .card-title {
            font-size: 1.3rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .card-artist {
            color: #667eea;
            font-weight: 500;
            margin-bottom: 0.5rem;
            font-size: 0.9rem;
        }
        
        .card-year {
            color: rgba(255, 255, 255, 0.5);
            font-size: 0.85rem;
            margin-bottom: 1rem;
        }
        
        .card-description {
            color: rgba(255, 255, 255, 0.7);
            font-size: 0.9rem;
            line-height: 1.5;
            margin-bottom: 1rem;
        }
        
        .card-actions {
            display: flex;
            gap: 1rem;
            padding-top: 1rem;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .btn-edit, .btn-delete {
            flex: 1;
            padding: 0.6rem;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            font-family: 'Inter', sans-serif;
        }
        
        .btn-edit {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }
        
        .btn-delete {
            background: rgba(231, 76, 60, 0.8);
            color: white;
        }
        
        .btn-edit:hover, .btn-delete:hover {
            transform: translateY(-2px);
            filter: brightness(1.05);
        }
        
        .fab {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            color: white;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
            transition: all 0.3s ease;
            z-index: 100;
        }
        
        .fab:hover {
            transform: scale(1.1);
            box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
        }
        
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.8);
            backdrop-filter: blur(20px);
            z-index: 2000;
            justify-content: center;
            align-items: center;
        }
        
        .modal.active {
            display: flex;
        }
        
        .modal-content {
            background: rgba(20, 20, 40, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 20px;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
            border: 1px solid rgba(255, 255, 255, 0.1);
            animation: slideUp 0.3s ease;
        }
        
        @keyframes slideUp {
            from {
                transform: translateY(50px);
                opacity: 0;
            }
            to {
                transform: translateY(0);
                opacity: 1;
            }
        }
        
        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }
        
        .modal-title {
            font-size: 1.5rem;
            font-weight: 700;
        }
        
        .close-modal {
            background: none;
            border: none;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .close-modal:hover {
            transform: rotate(90deg);
        }
        
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        .form-label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 500;
            color: rgba(255, 255, 255, 0.8);
        }
        
        .form-input, .form-textarea {
            width: 100%;
            padding: 0.8rem;
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 10px;
            color: white;
            font-family: 'Inter', sans-serif;
            transition: all 0.3s ease;
        }
        
        .form-input:focus, .form-textarea:focus {
            outline: none;
            border-color: #667eea;
            background: rgba(255, 255, 255, 0.15);
        }
        
        .form-textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .btn-submit {
            width: 100%;
            padding: 0.8rem;
            background: linear-gradient(135deg, #667eea, #764ba2);
            border: none;
            border-radius: 10px;
            color: white;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-submit:hover {
            transform: translateY(-2px);
            filter: brightness(1.05);
        }
        
        .loading {
            text-align: center;
            padding: 4rem;
        }
        
        .spinner {
            width: 50px;
            height: 50px;
            border: 3px solid rgba(255, 255, 255, 0.3);
            border-top-color: #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 1rem;
        }
        
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
        
        .empty-state {
            text-align: center;
            padding: 4rem;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 20px;
        }
        
        .empty-icon {
            font-size: 4rem;
            color: #667eea;
            margin-bottom: 1rem;
        }
        
        @media (max-width: 768px) {
            .hero-title {
                font-size: 2.5rem;
            }
            
            .gallery-grid {
                grid-template-columns: 1fr;
            }
            
            .stats-grid {
                grid-template-columns: 1fr;
            }
            
            .nav-links {
                gap: 1rem;
            }
        }
    </style>
</head>
<body>
    <div class="animated-bg"></div>
    
    <nav class="navbar" id="navbar">
        <div class="nav-container">
            <div class="logo">ARTSPACE</div>
            <div class="nav-links">
                <a class="nav-link" onclick="loadPaintings()">Галерея</a>
                <a class="nav-link" onclick="showStats()">Статистика</a>
            </div>
        </div>
    </nav>
    
    <section class="hero">
        <div class="hero-content">
            <h1 class="hero-title">Искусство в каждой детали</h1>
            <p class="hero-subtitle">Исследуйте коллекцию шедевров мирового искусства</p>
        </div>
    </section>
    
    <section class="stats-section" id="statsSection" style="display: none;">
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-icon"><i class="fas fa-palette"></i></div>
                <div class="stat-number" id="totalPaintings">0</div>
                <div class="stat-label">Всего картин</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon"><i class="fas fa-user-artist"></i></div>
                <div class="stat-number" id="totalArtists">0</div>
                <div class="stat-label">Художников</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon"><i class="fas fa-clock"></i></div>
                <div class="stat-number" id="oldestYear">-</div>
                <div class="stat-label">Самая старая</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon"><i class="fas fa-calendar"></i></div>
                <div class="stat-number" id="newestYear">-</div>
                <div class="stat-label">Самая новая</div>
            </div>
        </div>
    </section>
    
    <section class="gallery-section">
        <h2 class="section-title">Коллекция</h2>
        <div class="gallery-grid" id="galleryGrid">
            <div class="loading">
                <div class="spinner"></div>
                <p>Загрузка галереи...</p>
            </div>
        </div>
    </section>
    
    <button class="fab" onclick="openAddModal()">
        <i class="fas fa-plus fa-2x"></i>
    </button>
    
    <div class="modal" id="modal">
        <div class="modal-content">
            <div class="modal-header">
                <h3 class="modal-title" id="modalTitle">Добавить картину</h3>
                <button class="close-modal" onclick="closeModal()">&times;</button>
            </div>
            <form id="paintingForm">
                <input type="hidden" id="paintingId">
                <div class="form-group">
                    <label class="form-label">Название картины *</label>
                    <input type="text" class="form-input" id="title" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Художник *</label>
                    <input type="text" class="form-input" id="artist" required>
                </div>
                <div class="form-group">
                    <label class="form-label">Год создания</label>
                    <input type="number" class="form-input" id="year">
                </div>
                <div class="form-group" id="imageUploadDiv">
                    <label class="form-label">Изображение *</label>
                    <input type="file" class="form-input" id="image" accept="image/*">
                </div>
                <div class="form-group">
                    <label class="form-label">Описание</label>
                    <textarea class="form-textarea" id="description"></textarea>
                </div>
                <button type="button" class="btn-submit" onclick="savePainting()">Сохранить</button>
            </form>
        </div>
    </div>
    
    <script>
        let currentEditId = null;
        
        window.addEventListener('scroll', function() {
            const navbar = document.getElementById('navbar');
            if (window.scrollY > 50) {
                navbar.classList.add('scrolled');
            } else {
                navbar.classList.remove('scrolled');
            }
        });
        
        async function loadPaintings() {
            try {
                const response = await fetch('/api/paintings');
                const paintings = await response.json();
                displayPaintings(paintings);
                hideStats();
            } catch (error) {
                console.error('Ошибка:', error);
            }
        }
        
        function displayPaintings(paintings) {
            const grid = document.getElementById('galleryGrid');
            
            if (paintings.length === 0) {
                grid.innerHTML = `
                    <div class="empty-state">
                        <div class="empty-icon"><i class="fas fa-images"></i></div>
                        <h3>Галерея пуста</h3>
                        <p>Добавьте первую картину, нажав на кнопку +</p>
                    </div>
                `;
                return;
            }
            
            grid.innerHTML = paintings.map((painting, index) => `
                <div class="art-card" style="animation-delay: ${index * 0.05}s">
                    <div class="card-image-wrapper">
                        <img src="${painting.image_url}" alt="${escapeHtml(painting.title)}" class="card-image" 
                             onerror="this.src='https://via.placeholder.com/600x450?text=Artwork'">
                        <div class="card-overlay">
                            <div>
                                <i class="fas fa-search-plus"></i> Подробнее
                            </div>
                        </div>
                    </div>
                    <div class="card-content">
                        <h3 class="card-title">${escapeHtml(painting.title)}</h3>
                        <p class="card-artist"><i class="fas fa-user"></i> ${escapeHtml(painting.artist)}</p>
                        ${painting.year ? `<p class="card-year"><i class="far fa-calendar-alt"></i> ${painting.year} год</p>` : ''}
                        <p class="card-description">${escapeHtml(painting.description || 'Нет описания')}</p>
                        <div class="card-actions">
                            <button class="btn-edit" onclick="openEditModal(${painting.id})">
                                <i class="fas fa-edit"></i> Редактировать
                            </button>
                            <button class="btn-delete" onclick="deletePainting(${painting.id})">
                                <i class="fas fa-trash"></i> Удалить
                            </button>
                        </div>
                    </div>
                </div>
            `).join('');
        }
        
        async function showStats() {
            try {
                const response = await fetch('/api/stats');
                const stats = await response.json();
                
                document.getElementById('totalPaintings').textContent = stats.total_paintings;
                document.getElementById('totalArtists').textContent = stats.total_artists;
                document.getElementById('oldestYear').textContent = stats.oldest_year || '-';
                document.getElementById('newestYear').textContent = stats.newest_year || '-';
                
                document.getElementById('statsSection').style.display = 'block';
                document.getElementById('statsSection').scrollIntoView({ behavior: 'smooth' });
            } catch (error) {
                console.error('Ошибка:', error);
            }
        }
        
        function hideStats() {
            document.getElementById('statsSection').style.display = 'none';
        }
        
        function openAddModal() {
            currentEditId = null;
            document.getElementById('modalTitle').textContent = 'Добавить картину';
            document.getElementById('paintingForm').reset();
            document.getElementById('paintingId').value = '';
            document.getElementById('imageUploadDiv').style.display = 'block';
            document.getElementById('modal').classList.add('active');
        }
        
        async function openEditModal(id) {
            try {
                const response = await fetch(`/api/paintings/${id}`);
                const painting = await response.json();
                
                currentEditId = id;
                document.getElementById('modalTitle').textContent = 'Редактировать картину';
                document.getElementById('paintingId').value = id;
                document.getElementById('title').value = painting.title;
                document.getElementById('artist').value = painting.artist;
                document.getElementById('year').value = painting.year || '';
                document.getElementById('description').value = painting.description || '';
                document.getElementById('imageUploadDiv').style.display = 'none';
                document.getElementById('modal').classList.add('active');
            } catch (error) {
                alert('Ошибка загрузки данных');
            }
        }
        
        function closeModal() {
            document.getElementById('modal').classList.remove('active');
        }
        
        async function savePainting() {
            const id = document.getElementById('paintingId').value;
            const title = document.getElementById('title').value;
            const artist = document.getElementById('artist').value;
            const year = document.getElementById('year').value;
            const description = document.getElementById('description').value;
            
            if (!title || !artist) {
                alert('Заполните обязательные поля');
                return;
            }
            
            const formData = new FormData();
            formData.append('title', title);
            formData.append('artist', artist);
            if (year) formData.append('year', year);
            if (description) formData.append('description', description);
            
            if (!id) {
                const imageFile = document.getElementById('image').files[0];
                if (!imageFile) {
                    alert('Выберите изображение');
                    return;
                }
                formData.append('image', imageFile);
            }
            
            try {
                let response;
                if (id) {
                    response = await fetch(`/api/paintings/${id}`, { method: 'PUT', body: formData });
                } else {
                    response = await fetch('/api/paintings', { method: 'POST', body: formData });
                }
                
                if (response.ok) {
                    closeModal();
                    loadPaintings();
                    alert(id ? 'Картина обновлена' : 'Картина добавлена');
                } else {
                    alert('Ошибка сохранения');
                }
            } catch (error) {
                alert('Ошибка');
            }
        }
        
        async function deletePainting(id) {
            if (confirm('Удалить картину?')) {
                try {
                    const response = await fetch(`/api/paintings/${id}`, { method: 'DELETE' });
                    if (response.ok) {
                        loadPaintings();
                        alert('Картина удалена');
                    }
                } catch (error) {
                    alert('Ошибка удаления');
                }
            }
        }
        
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        window.onclick = function(event) {
            const modal = document.getElementById('modal');
            if (event.target === modal) {
                closeModal();
            }
        }
        
        loadPaintings();
    </script>
</body>
</html>'''

def get_home_page(request: Request):
    """Return the home page HTML"""
    return HTMLResponse(content=HTML_TEMPLATE)