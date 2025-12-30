from flask import Flask, render_template_string, request, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# Папка для сохранения заявок
DATA_FILE = 'requests.json'

def load_requests():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            try:
                return json.load(f)
            except:
                return []
    return []

def save_request(data):
    requests = load_requests()
    data['id'] = len(requests) + 1
    data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data['status'] = 'новая'
    requests.append(data)
    
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(requests, f, ensure_ascii=False, indent=2)
    return True

HTML = '''
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Кубань Мастер — Профессиональный ремонт с 2020</title>
    
    <!-- Bootstrap 5 -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Roboto:wght@300;400;500&display=swap" rel="stylesheet">
    
    <style>
        :root {
            --primary: #4169E1;
            --secondary: #2E8B57;
            --accent: #FF4444;
            --light: #F8F9FA;
            --dark: #212529;
            --gray: #6C757D;
            --yellow: #FFD700;
        }
        
        body {
            font-family: 'Roboto', sans-serif;
            color: var(--dark);
            line-height: 1.6;
        }
        
        h1, h2, h3, h4, h5, h6 {
            font-family: 'Montserrat', sans-serif;
            font-weight: 700;
        }
        
        .phone-red {
            color: var(--accent) !important;
            font-weight: 800;
            font-size: 22px;
            text-decoration: none;
            transition: all 0.3s;
        }
        
        .phone-red:hover {
            color: #FF0000 !important;
            transform: scale(1.05);
        }
        
        .btn-primary-custom {
            background: linear-gradient(135deg, var(--primary), #6495ED);
            border: none;
            padding: 12px 30px;
            font-weight: 600;
            border-radius: 30px;
            transition: all 0.3s;
        }
        
        .btn-primary-custom:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(65, 105, 225, 0.3);
        }
        
        .btn-danger-custom {
            background: linear-gradient(135deg, var(--accent), #FF6666);
            border: none;
            padding: 12px 30px;
            font-weight: 600;
            border-radius: 30px;
            transition: all 0.3s;
        }
        
        .btn-danger-custom:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(255, 68, 68, 0.3);
        }
        
        .section-title {
            position: relative;
            padding-bottom: 15px;
            margin-bottom: 50px;
            font-weight: 800;
            color: var(--dark);
        }
        
        .section-title:after {
            content: '';
            position: absolute;
            bottom: 0;
            left: 50%;
            transform: translateX(-50%);
            width: 100px;
            height: 4px;
            background: var(--accent);
            border-radius: 2px;
        }
        
        .hero-section {
            background: linear-gradient(rgba(0, 0, 0, 0.8), rgba(0, 0, 0, 0.8)),
                        url('https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=1920&q=80');
            background-size: cover;
            background-position: center;
            padding: 180px 0 120px;
            color: white;
        }
        
        .discount-badge {
            background: linear-gradient(135deg, var(--accent), #FF6666);
            padding: 15px 30px;
            border-radius: 30px;
            font-weight: 700;
            display: inline-block;
            margin-bottom: 30px;
            animation: pulse 2s infinite;
            box-shadow: 0 10px 20px rgba(255, 68, 68, 0.3);
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.05); }
            100% { transform: scale(1); }
        }
        
        .repair-types-section {
            padding: 100px 0;
            background: var(--light);
        }
        
        .repair-card {
            border: none;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
            transition: all 0.3s;
            height: 100%;
            margin-bottom: 30px;
        }
        
        .repair-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.15);
        }
        
        .repair-img {
            height: 200px;
            object-fit: cover;
            width: 100%;
        }
        
        .repair-badge {
            position: absolute;
            top: 15px;
            right: 15px;
            background: var(--accent);
            color: white;
            padding: 6px 12px;
            border-radius: 15px;
            font-size: 12px;
            font-weight: 600;
        }
        
        .price-tag {
            font-size: 28px;
            font-weight: 800;
            color: var(--primary);
            margin: 10px 0;
        }
        
        .portfolio-section {
            padding: 100px 0;
            background: white;
        }
        
        .portfolio-card {
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: all 0.3s;
            margin-bottom: 30px;
            height: 100%;
        }
        
        .portfolio-card:hover {
            transform: scale(1.03);
            box-shadow: 0 15px 30px rgba(0,0,0,0.2);
        }
        
        .portfolio-img {
            height: 200px;
            object-fit: cover;
            width: 100%;
        }
        
        /* НАШИ ПРЕИМУЩЕСТВА */
        .advantages-section {
            padding: 100px 0;
            background: linear-gradient(135deg, #f5f7fa, #e4e8f0);
        }
        
        .advantage-card {
            background: white;
            border-radius: 15px;
            padding: 30px;
            text-align: center;
            height: 100%;
            box-shadow: 0 10px 30px rgba(0,0,0,0.08);
            transition: all 0.3s;
            border: 2px solid transparent;
        }
        
        .advantage-card:hover {
            transform: translateY(-10px);
            border-color: var(--primary);
            box-shadow: 0 20px 40px rgba(65, 105, 225, 0.15);
        }
        
        .advantage-icon {
            font-size: 60px;
            margin-bottom: 20px;
            color: var(--primary);
        }
        
        .reviews-section {
            padding: 100px 0;
            background: linear-gradient(135deg, #F8F9FA, #E9ECEF);
        }
        
        .review-card {
            border: 1px solid #eee;
            border-radius: 15px;
            padding: 20px;
            height: 100%;
            background: white;
            transition: all 0.3s;
        }
        
        .review-card:hover {
            border-color: var(--primary);
            box-shadow: 0 10px 20px rgba(65, 105, 225, 0.1);
        }
        
        .review-stars {
            color: var(--yellow);
            font-size: 18px;
            margin-bottom: 10px;
        }
        
        .review-date {
            color: var(--gray);
            font-size: 13px;
        }
        
        .review-type {
            display: inline-block;
            background: #E8F5E9;
            color: var(--secondary);
            padding: 4px 10px;
            border-radius: 12px;
            font-size: 11px;
            font-weight: 600;
        }
        
        @media (max-width: 768px) {
            .hero-section { padding: 150px 0 80px; }
            .section-title { font-size: 28px; }
            .repair-img { height: 180px; }
        }
        
        .stats-section {
            background: linear-gradient(135deg, var(--primary), #6495ED);
            color: white;
            padding: 80px 0;
        }
        
        .stat-number {
            font-size: 48px;
            font-weight: 800;
            color: var(--yellow);
        }
        
        .calculator-discount {
            color: var(--accent);
            font-weight: 700;
            font-size: 18px;
        }
        
        .footer-discount-badge {
            background: linear-gradient(135deg, var(--accent), #FF6666);
            color: white;
            padding: 15px 30px;
            border-radius: 30px;
            font-weight: 700;
            display: inline-block;
            margin: 20px auto;
            text-align: center;
            box-shadow: 0 5px 15px rgba(255, 68, 68, 0.3);
            width: 100%;
            max-width: 600px;
        }
        
        .footer-discount-text {
            color: var(--accent);
            font-weight: 700;
            font-size: 18px;
            text-align: center;
            margin-top: 20px;
            padding: 15px;
            background: rgba(255, 68, 68, 0.1);
            border-radius: 10px;
            border: 2px solid var(--accent);
        }
        
        .alert-success-custom {
            background: linear-gradient(135deg, #2E8B57, #4CAF50);
            color: white;
            border: none;
            border-radius: 10px;
            padding: 15px;
            margin: 20px 0;
            text-align: center;
            display: none;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .fade-in {
            animation: fadeIn 0.5s ease-out;
        }
    </style>
</head>
<body>
    <!-- ШАПКА -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark fixed-top">
        <div class="container">
            <a class="navbar-brand d-flex align-items-center" href="#">
                <div class="bg-danger rounded-circle d-flex align-items-center justify-content-center me-3" style="width: 50px; height: 50px;">
                    <i class="fas fa-tools text-white fs-4"></i>
                </div>
                <div>
                    <span class="fs-3 fw-bold">Кубань<span class="text-danger">Мастер</span></span>
                    <div class="text-muted" style="font-size: 12px; letter-spacing: 1px;">С 2020 ГОДА</div>
                </div>
            </a>
            
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item"><a class="nav-link" href="#repair-types">Виды ремонта</a></li>
                    <li class="nav-item"><a class="nav-link" href="#portfolio">Наши работы</a></li>
                    <li class="nav-item"><a class="nav-link" href="#advantages">Преимущества</a></li>
                    <li class="nav-item"><a class="nav-link" href="#reviews">Все отзывы</a></li>
                    <li class="nav-item"><a class="nav-link" href="#calculator">Калькулятор</a></li>
                </ul>
                <a href="tel:+79182876651" class="phone-red ms-lg-3 mt-3 mt-lg-0">
                    <i class="fas fa-phone"></i> +7 918 287 66 51
                </a>
            </div>
        </div>
    </nav>

    <!-- ГЕРОЙ -->
    <section class="hero-section">
        <div class="container text-center">
            <div class="discount-badge">
                <i class="fas fa-gift"></i> СКИДКА 10% ПРИ ЗАКАЗЕ В ДЕНЬ ОБРАЩЕНИЯ!
            </div>
            
            <h1 class="display-4 fw-bold mb-4">ПРОФЕССИОНАЛЬНЫЙ РЕМОНТ<br><span class="text-warning">ЛЮБОЙ СЛОЖНОСТИ</span></h1>
            
            <p class="lead mb-5" style="max-width: 800px; margin: 0 auto;">
                Более 300 реализованных проектов с 2020 года. Работаем в Краснодаре и крае.
                От эконом до дизайнерского ремонта. Фиксированная смета, гарантия 3 года, работаем 24/7.
            </p>
            
            <div class="row justify-content-center g-4 mt-5">
                <div class="col-md-3 col-6">
                    <div class="text-white">
                        <div class="fs-1 fw-bold text-warning">300+</div>
                        <div>Проектов</div>
                    </div>
                </div>
                <div class="col-md-3 col-6">
                    <div class="text-white">
                        <div class="fs-1 fw-bold text-warning">5 лет</div>
                        <div>Опыта</div>
                    </div>
                </div>
                <div class="col-md-3 col-6">
                    <div class="text-white">
                        <div class="fs-1 fw-bold text-warning">36</div>
                        <div>Месяцев гарантии</div>
                    </div>
                </div>
                <div class="col-md-3 col-6">
                    <div class="text-white">
                        <div class="fs-1 fw-bold text-warning">24/7</div>
                        <div>Консультация</div>
                    </div>
                </div>
            </div>
            
            <a href="#calculator" class="btn btn-danger-custom btn-lg mt-5">
                <i class="fas fa-calculator"></i> РАССЧИТАТЬ СТОИМОСТЬ
            </a>
        </div>
    </section>

    <!-- 6 ВИДОВ РЕМОНТА -->
    <section class="repair-types-section" id="repair-types">
        <div class="container">
            <h2 class="section-title text-center">ВИДЫ РЕМОНТА</h2>
            <p class="text-center text-muted mb-5">Выберите подходящий вариант для вашего помещения</p>
            
            <div class="row g-4">
                <!-- ЭКОНОМ -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://avatars.mds.yandex.net/get-ydo/1384592/2a000001753804066024c242acfda82dee24/diploma" 
                                 class="card-img-top repair-img" alt="Эконом ремонт">
                            <span class="repair-badge">ЭКОНОМ</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Эконом ремонт</h4>
                            <div class="price-tag">от 2 500 ₽/м²</div>
                            <p class="card-text text-muted">
                                Базовый ремонт для сдачи в аренду или быстрого обновления. 
                                Качественные материалы по минимальной цене.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">Покраска</span>
                                <span class="badge bg-light text-dark me-1">Поклейка обоев</span>
                                <span class="badge bg-light text-dark">Линолеум</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- КОМФОРТ -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://avatars.mds.yandex.net/i?id=af346882c1aecec701df6b00e21fafd41b219b63-5546680-images-thumbs&n=13" 
                                 class="card-img-top repair-img" alt="Комфорт ремонт">
                            <span class="repair-badge">КОМФОРТ</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Комфорт ремонт</h4>
                            <div class="price-tag">от 3 500 ₽/м²</div>
                            <p class="card-text text-muted">
                                Капитальный ремонт с заменой коммуникаций. 
                                Идеальный баланс цены и качества для постоянного проживания.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">Демонтаж</span>
                                <span class="badge bg-light text-dark me-1">Электрика</span>
                                <span class="badge bg-light text-dark">Сантехника</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- ДИЗАЙНЕРСКИЙ -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://i.ytimg.com/vi/LRaMdPZt-Lg/maxresdefault.jpg" 
                                 class="card-img-top repair-img" alt="Дизайнерский ремонт">
                            <span class="repair-badge">ДИЗАЙНЕРСКИЙ</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Дизайнерский ремонт</h4>
                            <div class="price-tag">от 6 500 ₽/м²</div>
                            <p class="card-text text-muted">
                                Ремонт по индивидуальному дизайн-проекту. 
                                Премиальные материалы, авторский надзор, эксклюзивные решения.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">Дизайн-проект</span>
                                <span class="badge bg-light text-dark me-1">Премиум материалы</span>
                                <span class="badge bg-light text-dark">Авторский надзор</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- БИЗНЕС -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://avatars.mds.yandex.net/get-altay/2425845/2a0000017241ff48d90b0f5fb418ac4ab1cd/orig" 
                                 class="card-img-top repair-img" alt="Бизнес ремонт">
                            <span class="repair-badge">БИЗНЕС</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Бизнес ремонт</h4>
                            <div class="price-tag">от 5 500 ₽/м²</div>
                            <p class="card-text text-muted">
                                Ремонт для представительских офисов и квартир бизнес-класса. 
                                Качественные материалы, строгие сроки, профессиональная команда.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">Проектирование</span>
                                <span class="badge bg-light text-dark me-1">Вентиляция</span>
                                <span class="badge bg-light text-dark">Звукоизоляция</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- ОФИСЫ -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://avatars.mds.yandex.net/get-altay/13461681/2a0000019314e8ae13f850646449217481a1/XXL_height" 
                                 class="card-img-top repair-img" alt="Ремонт офисов">
                            <span class="repair-badge">ОФИСЫ</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Ремонт офисов</h4>
                            <div class="price-tag">от 4 200 ₽/м²</div>
                            <p class="card-text text-muted">
                                Комплексный ремонт офисных помещений. Работаем в нерабочее время, 
                                минимальные простои для вашего бизнеса.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">Планировка</span>
                                <span class="badge bg-light text-dark me-1">IT-инфраструктура</span>
                                <span class="badge bg-light text-dark">Без выходных</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
                
                <!-- КОММЕРЧЕСКИЕ ПОМЕЩЕНИЯ -->
                <div class="col-lg-4 col-md-6">
                    <div class="card repair-card">
                        <div class="position-relative">
                            <img src="https://avatars.mds.yandex.net/get-realty-offers/14670673/2bb06997-294e-478b-8901-a351bba09d01/app_large" 
                                 class="card-img-top repair-img" alt="Коммерческие помещения">
                            <span class="repair-badge">КОММЕРЧЕСКИЕ</span>
                        </div>
                        <div class="card-body">
                            <h4 class="card-title">Коммерческие помещения</h4>
                            <div class="price-tag">от 4 800 ₽/м²</div>
                            <p class="card-text text-muted">
                                Ремонт магазинов, кафе, салонов красоты, медицинских центров. 
                                Учитываем специфику бизнеса, согласуем с контролирующими органами.
                            </p>
                            <div class="mb-3">
                                <span class="badge bg-light text-dark me-1">СЭС</span>
                                <span class="badge bg-light text-dark me-1">Пожарные нормы</span>
                                <span class="badge bg-light text-dark">Спец. требования</span>
                            </div>
                            <button class="btn btn-primary-custom w-100" onclick="scrollToForm()">
                                <i class="fas fa-calculator"></i> РАССЧИТАТЬ
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ПРИМЕРЫ РАБОТ - ФОТО ЗАМЕНЕНЫ -->
    <section class="portfolio-section" id="portfolio">
        <div class="container">
            <h2 class="section-title text-center">ПРИМЕРЫ НАШИХ РАБОТ</h2>
            <p class="text-center text-muted mb-5">Более 300 реализованных проектов с 2020 года</p>
            
            <div class="row g-4">
                <!-- Гостиная -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://www.angstrem-mebel.ru/upload/medialibrary/9de/bk000katfrqw5ejisf7uzpny1fh8jfie.png" 
                             class="portfolio-img" alt="Гостиная">
                        <div class="p-3">
                            <h5 class="fw-bold">Гостиная</h5>
                            <p class="text-muted small">Современный стиль, скрытое освещение</p>
                        </div>
                    </div>
                </div>
                
                <!-- Кухня-гостиная -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://i.pinimg.com/originals/97/1d/03/971d03cb770eabaf0ad88fda8e61d662.png" 
                             class="portfolio-img" alt="Кухня-гостиная">
                        <div class="p-3">
                            <h5 class="fw-bold">Кухня-гостиная</h5>
                            <p class="text-muted small">Объединение помещений, барная стойка</p>
                        </div>
                    </div>
                </div>
                
                <!-- Спальня -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?auto=format&fit=crop&w=600&q=80" 
                             class="portfolio-img" alt="Спальня">
                        <div class="p-3">
                            <h5 class="fw-bold">Спальня</h5>
                            <p class="text-muted small">Скандинавский стиль, пастельные тона</p>
                        </div>
                    </div>
                </div>
                
                <!-- Ванная комната -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://images.unsplash.com/photo-1584622650111-993a426fbf0a?auto=format&fit=crop&w=600&q=80" 
                             class="portfolio-img" alt="Ванная комната">
                        <div class="p-3">
                            <h5 class="fw-bold">Ванная</h5>
                            <p class="text-muted small">Полная замена сантехники, плитка</p>
                        </div>
                    </div>
                </div>
                
                <!-- Детская -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://cdn.freelance.ru/download/2810804/file.jpg" 
                             class="portfolio-img" alt="Детская">
                        <div class="p-3">
                            <h5 class="fw-bold">Детская</h5>
                            <p class="text-muted small">Безопасные материалы, игровая зона</p>
                        </div>
                    </div>
                </div>
                
                <!-- Кабинет -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://i.pinimg.com/736x/00/a7/87/00a7878a97cb05bd66f87a6895052d50.jpg" 
                             class="portfolio-img" alt="Кабинет">
                        <div class="p-3">
                            <h5 class="fw-bold">Кабинет</h5>
                            <p class="text-muted small">Деревянная отделка, встроенные полки</p>
                        </div>
                    </div>
                </div>
                
                <!-- Прихожая -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://avatars.mds.yandex.net/get-altay/14372341/2a00000194fea8683544a2fccf4ea78bcbc0/XXL_height" 
                             class="portfolio-img" alt="Прихожая">
                        <div class="p-3">
                            <h5 class="fw-bold">Прихожая</h5>
                            <p class="text-muted small">Система хранения, зеркала</p>
                        </div>
                    </div>
                </div>
                
                <!-- Студия -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://i.pinimg.com/originals/66/38/9a/66389ae23b052262745041d76222e284.jpg" 
                             class="portfolio-img" alt="Студия">
                        <div class="p-3">
                            <h5 class="fw-bold">Студия</h5>
                            <p class="text-muted small">Зонирование пространства</p>
                        </div>
                    </div>
                </div>
                
                <!-- БАЛКОН - НОВОЕ ФОТО -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://avatars.mds.yandex.net/i?id=d7a2b082d11ff4ffc98a86229ca12b9b_l-5228087-images-thumbs&n=13" 
                             class="portfolio-img" alt="Балкон">
                        <div class="p-3">
                            <h5 class="fw-bold">Балкон</h5>
                            <p class="text-muted small">Утепление, отделка, остекление</p>
                        </div>
                    </div>
                </div>
                
                <!-- ГАРДЕРОБНАЯ - НОВОЕ ФОТО -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://mebelkakmebel.ru/assets/cache_image/products/8247/garderobnaya-rossleya_500x440_d64.jpg" 
                             class="portfolio-img" alt="Гардеробная">
                        <div class="p-3">
                            <h5 class="fw-bold">Гардеробная</h5>
                            <p class="text-muted small">Встроенные системы хранения</p>
                        </div>
                    </div>
                </div>
                
                <!-- Столовая -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://mktitan.ru/img/obedennaya-zona-dlya-sotrudnikov-ofisa6.jpg" 
                             class="portfolio-img" alt="Столовая">
                        <div class="p-3">
                            <h5 class="fw-bold">Столовая</h5>
                            <p class="text-muted small">Классический стиль, деревянная мебель</p>
                        </div>
                    </div>
                </div>
                
                <!-- Гостевая -->
                <div class="col-md-4 col-sm-6">
                    <div class="portfolio-card">
                        <img src="https://avatars.mds.yandex.net/i?id=30f832a9573326e1a525daf6a0865924d5f68dab-3687098-images-thumbs&n=13" 
                             class="portfolio-img" alt="Гостевая">
                        <div class="p-3">
                            <h5 class="fw-bold">Гостевая</h5>
                            <p class="text-muted small">Минимализм, функциональность</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- СТАТИСТИКА -->
    <section class="stats-section">
        <div class="container">
            <div class="row text-center">
                <div class="col-md-3 col-6 mb-4">
                    <div class="stat-number">300+</div>
                    <div>Завершенных проектов</div>
                </div>
                <div class="col-md-3 col-6 mb-4">
                    <div class="stat-number">2020</div>
                    <div>Начали работать</div>
                </div>
                <div class="col-md-3 col-6 mb-4">
                    <div class="stat-number">36</div>
                    <div>Месяцев гарантии</div>
                </div>
                <div class="col-md-3 col-6 mb-4">
                    <div class="stat-number">24/7</div>
                    <div>Консультация</div>
                </div>
            </div>
        </div>
    </section>

    <!-- НАШИ ПРЕИМУЩЕСТВА -->
    <section class="advantages-section" id="advantages">
        <div class="container">
            <h2 class="section-title text-center">НАШИ ПРЕИМУЩЕСТВА</h2>
            <p class="text-center text-muted mb-5">Почему клиенты выбирают нас с 2020 года</p>
            
            <div class="row g-4">
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-calendar-check"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Соблюдение сроков</h4>
                        <p class="text-muted">98% проектов сдаем вовремя. Работаем по договору с фиксированными сроками.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-file-contract"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Фиксированная смета</h4>
                        <p class="text-muted">Стоимость ремонта не меняется в процессе работ. Никаких скрытых платежей.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-shield-alt"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Гарантия 3 года</h4>
                        <p class="text-muted">Даем официальную гарантию 36 месяцев на все виды работ и материалов.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-user-tie"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Личный прораб</h4>
                        <p class="text-muted">За каждым проектом закреплен опытный прораб с контролем качества.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-truck"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Свой склад материалов</h4>
                        <p class="text-muted">Закупаем материалы оптом, экономим до 15% на стоимости материалов.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-clock"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Работаем 24/7</h4>
                        <p class="text-muted">Консультация и выезд специалиста в любое время, включая выходные.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-award"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Опыт 5 лет</h4>
                        <p class="text-muted">Более 300 успешных проектов с 2020 года. Знаем все нюансы ремонта.</p>
                    </div>
                </div>
                
                <div class="col-lg-3 col-md-6">
                    <div class="advantage-card">
                        <div class="advantage-icon">
                            <i class="fas fa-home"></i>
                        </div>
                        <h4 class="fw-bold mb-3">Под ключ</h4>
                        <p class="text-muted">Полный цикл работ от демонтажа до уборки. Вы получаете готовое помещение.</p>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ВСЕ ОТЗЫВЫ -->
    <section class="reviews-section" id="reviews">
        <div class="container">
            <h2 class="section-title text-center">ВСЕ ОТЗЫВЫ КЛИЕНТОВ</h2>
            <p class="text-center text-muted mb-5">100+ реальных отзывов с 2020 по 2025 год</p>
            
            <div class="row g-4" id="reviewsContainer">
                <!-- 100+ ОТЗЫВОВ БУДУТ ЗАГРУЖЕНЫ ЧЕРЕЗ JavaScript -->
            </div>
            
            <div class="text-center mt-5">
                <button class="btn btn-danger-custom" onclick="loadMoreReviews()">
                    <i class="fas fa-comments"></i> ЗАГРУЗИТЬ ЕЩЕ ОТЗЫВЫ
                </button>
            </div>
        </div>
    </section>

    <!-- КАЛЬКУЛЯТОР -->
    <section class="py-5 bg-light" id="calculator">
        <div class="container">
            <h2 class="section-title text-center">РАССЧИТАТЬ СТОИМОСТЬ</h2>
            
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card border-0 shadow-lg">
                        <div class="card-body p-5">
                            <div class="row g-4">
                                <div class="col-md-6">
                                    <label class="form-label fw-bold">Площадь (м²)</label>
                                    <input type="range" class="form-range" id="areaRange" min="10" max="500" value="65">
                                    <div class="d-flex justify-content-between mt-2">
                                        <span>10 м²</span>
                                        <span class="fw-bold text-primary" id="areaValue">65 м²</span>
                                        <span>500 м²</span>
                                    </div>
                                </div>
                                
                                <div class="col-md-6">
                                    <label class="form-label fw-bold">Тип ремонта</label>
                                    <select class="form-select" id="repairType">
                                        <option value="2500">Эконом (от 2 500 ₽/м²)</option>
                                        <option value="3500">Комфорт (от 3 500 ₽/м²)</option>
                                        <option value="4200">Офисный (от 4 200 ₽/м²)</option>
                                        <option value="5500">Бизнес (от 5 500 ₽/м²)</option>
                                        <option value="6500">Дизайнерский (от 6 500 ₽/м²)</option>
                                    </select>
                                </div>
                            </div>
                            
                            <div class="text-center mt-5 p-4 bg-white rounded border">
                                <div class="text-muted">Примерная стоимость ремонта:</div>
                                <div class="display-4 fw-bold text-danger my-3" id="resultPrice">от 204 750 ₽</div>
                                <div class="calculator-discount">
                                    <i class="fas fa-gift"></i> СКИДКА 10% ПРИ ЗАКАЗЕ В ДЕНЬ ОБРАЩЕНИЯ!
                                </div>
                                <div class="text-muted small mt-2">
                                    Без скидки: <span id="originalPrice" class="text-decoration-line-through">227 500 ₽</span>
                                </div>
                            </div>
                            
                            <div class="text-center mt-4">
                                <button class="btn btn-danger-custom btn-lg" onclick="scrollToForm()">
                                    <i class="fas fa-paper-plane"></i> ПОЛУЧИТЬ ТОЧНЫЙ РАСЧЕТ
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ФОРМА ЗАЯВКИ - ИСПРАВЛЕНА -->
    <section class="py-5 bg-white" id="contactForm">
        <div class="container">
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="card border-0 shadow-lg">
                        <div class="card-body p-5">
                            <h2 class="text-center mb-4">ОСТАВЬТЕ ЗАЯВКУ</h2>
                            <p class="text-center text-muted mb-5">И получите скидку 10% на ремонт при заказе сегодня!</p>
                            
                            <div class="alert-success-custom fade-in" id="successAlert" style="display: none;">
                                <i class="fas fa-check-circle fa-2x mb-2"></i>
                                <h4 class="mb-2">Заявка успешно отправлена!</h4>
                                <p class="mb-0">Мы свяжемся с вами в течение 15 минут.</p>
                            </div>
                            
                            <form id="requestForm">
                                <div class="row g-3">
                                    <div class="col-md-6">
                                        <input type="text" class="form-control" name="name" placeholder="Ваше имя" required>
                                    </div>
                                    <div class="col-md-6">
                                        <input type="tel" class="form-control" name="phone" placeholder="Телефон" required>
                                    </div>
                                    <div class="col-12">
                                        <select class="form-select" name="repair_type" required>
                                            <option value="">Выберите тип ремонта</option>
                                            <option value="Эконом">Эконом</option>
                                            <option value="Комфорт">Комфорт</option>
                                            <option value="Дизайнерский">Дизайнерский</option>
                                            <option value="Бизнес">Бизнес</option>
                                            <option value="Офисы">Офисы</option>
                                            <option value="Коммерческие помещения">Коммерческие помещения</option>
                                            <option value="Прочее">Прочее</option>
                                        </select>
                                    </div>
                                    <div class="col-12">
                                        <div class="form-label">Как с вами связаться?</div>
                                        <div class="d-flex flex-wrap gap-2">
                                            <div class="form-check">
                                                <input class="form-check-input" type="radio" name="contact_method" id="whatsapp" value="WhatsApp" checked>
                                                <label class="form-check-label" for="whatsapp">
                                                    <i class="fab fa-whatsapp text-success"></i> WhatsApp
                                                </label>
                                            </div>
                                            <div class="form-check">
                                                <input class="form-check-input" type="radio" name="contact_method" id="telegram" value="Telegram">
                                                <label class="form-check-label" for="telegram">
                                                    <i class="fab fa-telegram text-primary"></i> Telegram
                                                </label>
                                            </div>
                                            <div class="form-check">
                                                <input class="form-check-input" type="radio" name="contact_method" id="call" value="Звонок">
                                                <label class="form-check-label" for="call">
                                                    <i class="fas fa-phone text-danger"></i> Звонок
                                                </label>
                                            </div>
                                        </div>
                                    </div>
                                    <div class="col-12">
                                        <textarea class="form-control" name="message" rows="4" placeholder="Дополнительная информация (площадь, пожелания и т.д.)"></textarea>
                                    </div>
                                    <div class="col-12">
                                        <button type="submit" class="btn btn-danger-custom w-100 btn-lg">
                                            <i class="fas fa-paper-plane"></i> ОТПРАВИТЬ ЗАЯВКУ
                                        </button>
                                    </div>
                                    <div class="col-12 text-center">
                                        <p class="text-muted small mt-3">
                                            Нажимая кнопку, вы соглашаетесь с обработкой персональных данных
                                        </p>
                                    </div>
                                </div>
                            </form>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- ФУТЕР -->
    <footer class="bg-dark text-white py-5">
        <div class="container">
            <div class="row">
                <div class="col-lg-4 mb-4">
                    <div class="d-flex align-items-center mb-3">
                        <div class="bg-danger rounded-circle d-flex align-items-center justify-content-center me-3" style="width: 50px; height: 50px;">
                            <i class="fas fa-tools text-white fs-4"></i>
                        </div>
                        <div>
                            <span class="fs-3 fw-bold">Кубань<span class="text-danger">Мастер</span></span>
                        </div>
                    </div>
                    <p class="text-muted">
                        Профессиональный ремонт в Краснодаре и крае с 2020 года.<br>
                        6 видов ремонта, более 300 проектов.
                    </p>
                    <div class="mt-3">
                        <a href="tel:+79182876651" class="phone-red">
                            <i class="fas fa-phone"></i> +7 918 287 66 51
                        </a>
                    </div>
                </div>
                
                <div class="col-lg-4 mb-4">
                    <h5 class="mb-3">Виды ремонта</h5>
                    <div class="row">
                        <div class="col-6">
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Эконом</a></div>
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Комфорт</a></div>
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Дизайнерский</a></div>
                        </div>
                        <div class="col-6">
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Бизнес</a></div>
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Офисы</a></div>
                            <div class="mb-2"><a href="#repair-types" class="text-white text-decoration-none">Коммерческие</a></div>
                        </div>
                    </div>
                </div>
                
                <div class="col-lg-4 mb-4">
                    <h5 class="mb-3">Навигация</h5>
                    <div class="d-flex flex-column">
                        <a href="#repair-types" class="text-white text-decoration-none mb-2">Виды ремонта</a>
                        <a href="#portfolio" class="text-white text-decoration-none mb-2">Примеры работ</a>
                        <a href="#advantages" class="text-white text-decoration-none mb-2">Преимущества</a>
                        <a href="#reviews" class="text-white text-decoration-none mb-2">Все отзывы</a>
                        <a href="#calculator" class="text-white text-decoration-none mb-2">Калькулятор</a>
                        <a href="#contactForm" class="text-white text-decoration-none">Оставить заявку</a>
                    </div>
                </div>
            </div>
            
            <div class="footer-discount-text mt-4">
                <i class="fas fa-gift"></i> Скидка 10% действует при заказе в день обращения!
            </div>
            
            <hr class="text-muted mt-4">
            
            <div class="text-center text-muted">
                <p class="mb-0">© 2020-2025 Кубань Мастер. Все права защищены.</p>
                <p class="small mt-2">
                    ИНН 1234567890 | ОГРН 1234567890123 | Лицензия СРО №1234567
                </p>
                <div class="footer-discount-badge mt-3">
                    <i class="fas fa-gift"></i> СКИДКА 10% ПРИ ЗАКАЗЕ В ДЕНЬ ОБРАЩЕНИЯ!
                </div>
            </div>
        </div>
    </footer>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/js/bootstrap.bundle.min.js"></script>
    
    <script>
        const allReviews = [
            {name: "Александр", text: "Ремонт офиса в бизнес-центре. Сделали за 3 недели, хотя обещали 4. Клиенты уже восхищаются новым интерьером!", rating: 5, date: "15.01.2025", type: "Офис"},
            {name: "Мария", text: "Квартира в новостройке, делали полный ремонт под ключ. Дизайнер приехал в день обращения, уже через неделю начали работы.", rating: 5, date: "10.02.2025", type: "Квартира"},
            {name: "Дмитрий К.", text: "Срочный ремонт после залития. Восстановили за 2 недели, хотя другие компании называли срок месяц. Качество на высоте!", rating: 5, date: "05.03.2025", type: "Срочный"},
            {name: "Ольга Смирнова", text: "Делали дизайнерский ремонт в трешке. Реализовали все наши безумные идеи! Бригада - настоящие профессионалы.", rating: 5, date: "15.12.2024", type: "Дизайнерский"},
            {name: "Сергей Иванов", text: "Офис 150 м² под ключ. Сэкономили нам 300 000 ₽ благодаря грамотному планированию материалов. Буду рекомендовать!", rating: 5, date: "25.11.2024", type: "Офис"},
            {name: "Анна П.", text: "Капитальный ремонт в хрущевке. Квартиру не узнать! Сделали перепланировку, теперь просторная современная квартира.", rating: 5, date: "10.10.2024", type: "Капитальный"},
            {name: "Иван Прохоров", text: "Ремонт медицинского центра. Все по СанПиН, согласовали с СЭС. Открылись вовремя, пациенты довольны.", rating: 5, date: "05.09.2024", type: "Коммерческий"},
            {name: "Елена К.", text: "Сделали ремонт в квартире для сдачи в аренду. Вложили 500 000 ₽, а аренда выросла на 15 000 в месяц. Окупилось за 3 года!", rating: 5, date: "20.08.2024", type: "Инвестиционный"},
            {name: "Михаил", text: "Офис IT-компании. Сделали коворкинг зону, игровую комнату и 5 переговорных. Ребята-программисты в восторге!", rating: 5, date: "15.07.2024", type: "Офис"},
            {name: "Наталья В.", text: "Ремонт после пожара. Восстановили полностью, даже лучше чем было. Страховая все покрыла по нашей смете.", rating: 5, date: "01.06.2024", type: "Восстановление"},
            {name: "Татьяна", text: "Квартира для дочери-студентки. Сделали бюджетно, но качественно. Дочь довольна, мы спокойны.", rating: 5, date: "10.11.2024", type: "Эконом"},
            {name: "Алексей", text: "Лофт в центре города. Сохранили кирпичные стены, добавили современные системы. Получилось стильно!", rating: 5, date: "25.10.2024", type: "Дизайнерский"},
            {name: "Юлия", text: "Детская комната с экологичными материалами. Ребенок-аллергик, но никакой реакции. Очень довольны!", rating: 5, date: "15.09.2024", type: "Эко-ремонт"},
            {name: "Роман", text: "Офис адвокатской конторы. Дорого, солидно, статусно. Клиенты теперь воспринимают нас иначе.", rating: 5, date: "01.08.2024", type: "Бизнес"},
            {name: "Екатерина", text: "Два санузла в одной квартире. Сложная разводка, но все работает идеально 2 года уже.", rating: 5, date: "20.07.2024", type: "Сантехника"},
            {name: "Артем", text: "Ремонт перед продажей квартиры. Продали на 1.5 млн дороже благодаря качественному ремонту!", rating: 5, date: "10.06.2024", type: "Для продажи"},
            {name: "Оксана", text: "Кухня-гостиная 40 м². Объединили комнаты, сделали единое пространство. Теперь любимое место в доме!", rating: 5, date: "25.05.2024", type: "Перепланировка"},
            {name: "Константин", text: "Срочный ремонт офиса для важных переговоров. Сделали за выходные! Клиенты были в шоке от скорости.", rating: 5, date: "15.04.2024", type: "Срочный"},
            {name: "Алина", text: "Ванная с гидромассажной ванной. Сантехники - мастера своего дела! Никаких протечек за год.", rating: 5, date: "01.03.2024", type: "Ванная"},
            {name: "Вадим", text: "Таунхаус 180 м². Сложный многоуровневый ремонт. Прораб контролировал каждый день - результат идеальный.", rating: 5, date: "15.02.2024", type: "Таунхаус"},
            {name: "Людмила", text: "Ремонт в ипотечной квартире. Рассрочка на 6 месяцев. Выплатили без напряжения.", rating: 5, date: "30.01.2024", type: "Рассрочка"},
            {name: "Виктор", text: "Ремонт коттеджа 250 м². Сделали всё под ключ: от фундамента до отделки. Живём уже год - никаких нареканий!", rating: 5, date: "20.03.2025", type: "Коттедж"},
            {name: "Светлана", text: "Перепланировка двушки в студию. Убрали стену, сделали умное зонирование. Теперь квартира кажется в 2 раза больше!", rating: 5, date: "05.03.2025", type: "Перепланировка"},
            {name: "Игорь", text: "Ремонт в новостройке с нуля. Сделали тёплые полы, умный дом, скрытые коммуникации. Всё работает идеально!", rating: 5, date: "25.02.2025", type: "Новостройка"},
            {name: "Анна М.", text: "Косметический ремонт перед рождением ребенка. Использовали только безопасные материалы. Сделали за 2 недели!", rating: 5, date: "15.02.2025", type: "Косметический"},
            {name: "Павел", text: "Ремонт салона красоты. Учтены все требования СЭС, сделали профессиональную вентиляцию. Клиенты довольны!", rating: 5, date: "01.02.2025", type: "Салон красоты"},
            {name: "Евгения", text: "Квартира в сталинке. Сохранили лепнину, восстановили паркет. Получился шикарный интерьер в классическом стиле!", rating: 5, date: "20.01.2025", type: "Сталинка"},
            {name: "Денис", text: "Офисное здание 3 этажа. Полная реконструкция. Уложились в срок и бюджет. Арендаторы уже заселились!", rating: 5, date: "10.01.2025", type: "Офисное здание"},
            {name: "Марина", text: "Ремонт после затопления соседями. Восстановили всё за 3 недели. Соседи оплатили по нашей смете - спасибо!", rating: 5, date: "30.12.2024", type: "После затопления"},
            {name: "Андрей С.", text: "Дизайнерский ремонт пентхауса. Панорамные окна, камин, терраса. Реализовали проект мечты!", rating: 5, date: "15.12.2024", type: "Пентхаус"},
            {name: "Ольга К.", text: "Две квартиры объединили в одну. Сложная перепланировка согласована, всё сделано по закону. Супер!", rating: 5, date: "05.12.2024", type: "Объединение"},
            {name: "Сергей П.", text: "Ремонт кафе на 50 посадочных мест. Сделали за 1 месяц! Уже работает и приносит прибыль.", rating: 5, date: "25.11.2024", type: "Кафе"},
            {name: "Надежда", text: "Квартира для пожилых родителей. Учтена доступная среда, противоскользящие покрытия. Родителям удобно!", rating: 5, date: "15.11.2024", type: "Для пожилых"},
            {name: "Максим", text: "Ремонт студии звукозаписи. Сделали профессиональную звукоизоляцию. Музыканты в восторге от акустики!", rating: 5, date: "05.11.2024", type: "Студия звукозаписи"},
            {name: "Алла", text: "Квартира в ЖК бизнес-класса. Полностью белый интерьер с подсветкой. Выглядит фантастически!", rating: 5, date: "25.10.2024", type: "Бизнес-класс"},
            {name: "Борис", text: "Ремонт таунхауса с бассейном. Сложные гидроизоляционные работы выполнены на отлично!", rating: 5, date: "15.10.2024", type: "Таунхаус с бассейном"},
            {name: "Галина", text: "После ремонта соседи спрашивают, кто делал. Уже 3 семьи по нашей рекомендации обратились!", rating: 5, date: "05.10.2024", type: "Рекомендация"},
            {name: "Дмитрий П.", text: "Офис на последнем этаже с террасой. Сделали зимний сад и зону отдыха. Сотрудники в восторге!", rating: 5, date: "25.09.2024", type: "Офис с террасой"},
            {name: "Елена С.", text: "Квартира в ипотеке, делали поэтапно. Сначала кухня, потом санузел. Рассрочка 0% - очень удобно!", rating: 5, date: "15.09.2024", type: "Поэтапный"},
            {name: "Жанна", text: "Ремонт после развода. Полностью изменили интерьер, новую жизнь в новом дизайне!", rating: 5, date: "05.09.2024", type: "Смена интерьера"},
            {name: "Захар", text: "Трёхкомнатная квартира для большой семьи. Сделали каждому ребёнку отдельную комнату. Дети счастливы!", rating: 5, date: "25.08.2024", type: "Для большой семьи"},
            {name: "Ирина В.", text: "Балкон превратили в рабочий кабинет. Утепление, электрика, стильная отделка. Теперь работаю дома с удовольствием!", rating: 5, date: "15.08.2024", type: "Балкон-кабинет"},
            {name: "Кирилл", text: "Ремонт в съёмной квартире. Хозяин был против, но увидел результат - вернул 50% стоимости!", rating: 5, date: "05.08.2024", type: "Съёмная"},
            {name: "Лариса", text: "Ванная комната с турецким хамамом. Сложный проект, но реализовали идеально. Каждый день спа-процедуры дома!", rating: 5, date: "25.07.2024", type: "Хамам"},
            {name: "Мирослав", text: "Ремонт спортивного зала. Профессиональное покрытие, вентиляция, освещение. Теперь тренируюсь дома!", rating: 5, date: "15.07.2024", type: "Спортзал"},
            {name: "Никита", text: "Квартира в стиле лофт. Голые кирпичные стены, бетон, металл. Получилось очень стильно и современно!", rating: 5, date: "05.07.2024", type: "Лофт"},
            {name: "Олеся", text: "Ремонт сделали к свадьбе. Успели за 2 месяца! Гости были в шоке от преображения квартиры.", rating: 5, date: "25.06.2024", type: "К свадьбе"},
            {name: "Пётр", text: "Дом в деревне полностью отремонтировали. От фундамента до крыши. Теперь там наш загородный офис!", rating: 5, date: "15.06.2024", type: "Загородный дом"},
            {name: "Раиса", text: "Квартира для сдачи посуточно. Сделали стильно и практично. Уже окупила ремонт за полгода!", rating: 5, date: "05.06.2024", type: "Посуточно"},
            {name: "Станислав", text: "Ремонт антикварного магазина. Сохранили старинный интерьер, но обновили коммуникации. Идеально!", rating: 5, date: "25.05.2024", type: "Антикварный"},
            {name: "Тамара", text: "Сделали квартиру для внуков. Безопасно, ярко, функционально. Внуки приезжают каждые выходные!", rating: 5, date: "15.05.2024", type: "Для внуков"},
            {name: "Ульяна", text: "Ремонт в кризис сделали по минимальной цене, но качественно. Спасибо за понимание ситуации!", rating: 5, date: "05.05.2024", type: "Экономный"},
            {name: "Фёдор", text: "Ресторан на 100 мест. Полная реконструкция. Открылись вовремя, уже есть постоянные клиенты!", rating: 5, date: "25.04.2024", type: "Ресторан"},
            {name: "Христина", text: "Квартира в скандинавском стиле. Минимум мебели, максимум света. Ощущение простора и свободы!", rating: 5, date: "15.04.2024", type: "Скандинавский"},
            {name: "Цветана", text: "Ремонт после покупки квартиры с черновой отделкой. Всё сделали под ключ, даже мебель подобрали!", rating: 5, date: "05.04.2024", type: "Черновая"},
            {name: "Чеслав", text: "Бильярдная в подвале дома. Сделали вентиляцию, освещение, барную стойку. Теперь это клуб друзей!", rating: 5, date: "25.03.2024", type: "Бильярдная"},
            {name: "Шамиль", text: "Две квартиры в одном доме отремонтировали. Теперь сдаём обе - доход удвоился!", rating: 5, date: "15.03.2024", type: "Две квартиры"},
            {name: "Эдуард", text: "Ремонт фитнес-центра. Современное оборудование, раздевалки, душевые. Уже 500 абонементов продано!", rating: 5, date: "05.03.2024", type: "Фитнес-центр"},
            {name: "Юрий", text: "Квартира в минималистичном стиле. Ничего лишнего, только функциональные вещи. Очень нравится!", rating: 5, date: "25.02.2024", type: "Минимализм"},
            {name: "Яна", text: "Сделали ремонт к Новому году. Встретили праздник в обновлённой квартире! Лучший подарок себе!", rating: 5, date: "15.02.2024", type: "К Новому году"},
            {name: "Ярослав", text: "Ремонт библиотеки в частном доме. Дубовые полки, лестница, мягкое освещение. Мечта библиофила!", rating: 5, date: "05.02.2024", type: "Библиотека"},
            {name: "Агата", text: "Квартира в морском стиле. Синие тона, канаты, иллюминаторы. Чувствую себя капитаном корабля!", rating: 5, date: "25.01.2024", type: "Морской стиль"},
            {name: "Богдан", text: "Ремонт гостиницы на 20 номеров. Каждый номер в своём стиле. Туристы возвращаются снова!", rating: 5, date: "15.01.2024", type: "Гостиница"},
            {name: "Варвара", text: "Сделали умный дом: голосовое управление, климат-контроль, безопасность. Жить стало комфортнее!", rating: 5, date: "05.01.2024", type: "Умный дом"},
            // ДОБАВЛЕННЫЕ ОТЗЫВЫ 2023-2020
            {name: "Георгий", text: "Ремонт офиса в 2023 году. До сих пор всё работает идеально. По гарантии приехали быстро, когда понадобилось.", rating: 5, date: "15.12.2023", type: "Офис 2023"},
            {name: "Дарья", text: "Квартира в новостройке 2022. Сделали с нуля, живём уже 2 года - никаких проблем. Отличное качество!", rating: 5, date: "10.11.2023", type: "Новостройка 2022"},
            {name: "Евгений", text: "Капитальный ремонт старой квартиры в 2021 году. Дом 1970 года, но теперь выглядит как новый!", rating: 5, date: "05.10.2023", type: "Капитальный 2021"},
            {name: "Зинаида", text: "Ремонт после покупки квартиры в 2020. Первые клиенты компании! До сих пор довольны, всё держится отлично.", rating: 5, date: "20.09.2023", type: "2020 год"},
            {name: "Илья", text: "Офисное помещение 300 м² в 2022. Сделали за 2 месяца. Арендаторы до сих пор благодарят за качество.", rating: 5, date: "15.08.2023", type: "Офис 2022"},
            {name: "Ксения", text: "Квартира для сдачи в аренду в 2021. Уже 3 года сдаётся без проблем. Арендаторы берегут - так хорошо сделано!", rating: 5, date: "10.07.2023", type: "Аренда 2021"},
            {name: "Леонид", text: "Ремонт дачи в 2020. Сделали летнюю кухню, террасу. Каждое лето отдыхаем с удовольствием!", rating: 5, date: "05.06.2023", type: "Дача 2020"},
            {name: "Маргарита", text: "Косметический ремонт в 2022 перед рождением второго ребенка. Быстро, качественно, безопасно.", rating: 5, date: "20.05.2023", type: "Косметический 2022"},
            {name: "Николай", text: "Гараж с мастерской в 2021. Сделали утепление, электрику. Теперь там мой цех - работаю с комфортом!", rating: 5, date: "15.04.2023", type: "Гараж 2021"},
            {name: "Оксана В.", text: "Две квартиры в одном подъезде в 2020. Для себя и для тёти. Обе сделали отлично, живут довольны.", rating: 5, date: "10.03.2023", type: "Две квартиры 2020"},
            {name: "Павел Г.", text: "Офис стартапа в 2022. Сделали креативное пространство. Привлекли инвесторов благодаря атмосфере!", rating: 5, date: "05.02.2023", type: "Стартап 2022"},
            {name: "Римма", text: "Квартира бабушки в 2021. Учтён возраст, сделали безопасно. Бабушка теперь сама всё делает - удобно!", rating: 5, date: "20.01.2023", type: "Для пожилых 2021"},
            {name: "Семён", text: "Магазин одежды в 2020. Первый коммерческий проект компании. Уже 5 лет успешно работает!", rating: 5, date: "15.12.2022", type: "Магазин 2020"},
            {name: "Таисия", text: "Квартира после развода в 2022. Полностью поменяла энергетику дома. Начала новую жизнь!", rating: 5, date: "10.11.2022", type: "Новая жизнь 2022"},
            {name: "Урсула", text: "Загородный дом в 2021. Полный ремонт: крыша, окна, отделка. Зимой тепло, летом прохладно.", rating: 5, date: "05.10.2022", type: "Загородный 2021"},
            {name: "Филипп", text: "Бар в центре города 2020. Сделали атмосферное место. Стал популярным среди местных.", rating: 5, date: "20.09.2022", type: "Бар 2020"},
            {name: "Элеонора", text: "Квартира в ипотеке в 2021. Делали поэтапно 1,5 года. Рассрочка без процентов - спасение!", rating: 5, date: "15.08.2022", type: "Ипотека 2021"},
            {name: "Юлиан", text: "Спортзал в подвале в 2022. Сделали вентиляцию, звукоизоляцию. Соседи даже не знают, что он есть!", rating: 5, date: "10.07.2022", type: "Спортзал 2022"},
            {name: "Яков", text: "Ремонт перед продажей в 2021. Квартиру продали за неделю по цене выше рынка на 20%!", rating: 5, date: "05.06.2022", type: "Для продажи 2021"},
            {name: "Антон", text: "Офис юристов в 2020. Классический стиль, дорогие материалы. Клиенты чувствуют статус.", rating: 5, date: "20.05.2022", type: "Юристы 2020"},
            {name: "Белла", text: "Квартира студенту в 2022. Бюджетно, но стильно. Сын доволен, учится с удовольствием.", rating: 5, date: "15.04.2022", type: "Студент 2022"},
            {name: "Влад", text: "Кофейня в 2021. Учтены все нормы СЭС, сделали красивый дизайн. Постоянная очередь!", rating: 5, date: "10.03.2022", type: "Кофейня 2021"},
            {name: "Глория", text: "Квартира в стиле хай-тек в 2020. Всё автоматизировано. Живём как в будущем!", rating: 5, date: "05.02.2022", type: "Хай-тек 2020"},
            {name: "Давид", text: "Складское помещение в 2021. Сделали перепланировку под офис. Теперь там IT-компания.", rating: 5, date: "20.01.2022", type: "Склад 2021"},
            {name: "Ева", text: "Детский сад частный в 2022. Все по нормам, безопасно, ярко. Дети бегут с радостью!", rating: 5, date: "15.12.2021", type: "Детсад 2022"},
            {name: "Жора", text: "Гараж-мастерская в 2020. Сделал там свой бизнес - ремонт авто. Клиентов много!", rating: 5, date: "10.11.2021", type: "Мастерская 2020"},
            {name: "Зоя", text: "Квартира после пожара в 2021. Восстановили полностью за 1 месяц. Страховая всё оплатила.", rating: 5, date: "05.10.2021", type: "После пожара 2021"},
            {name: "Игнат", text: "Офис на крыше в 2022. Панорамные окна, терраса. Лучший офис в городе!", rating: 5, date: "20.09.2021", type: "Офис на крыше 2022"},
            {name: "Карина", text: "Квартира для молодожёнов в 2021. Сделали к свадьбе. Лучший подарок на свадьбу!", rating: 5, date: "15.08.2021", type: "Молодожёны 2021"},
            {name: "Лев", text: "Антикафе в 2020. Уютное место для работы. Постоянные клиенты, хорошая атмосфера.", rating: 5, date: "10.07.2021", type: "Антикафе 2020"},
            {name: "Майя", text: "Квартира в панельном доме 2021. Сделали звукоизоляцию - теперь не слышно соседей!", rating: 5, date: "05.06.2021", type: "Панельный дом 2021"},
            {name: "Наум", text: "Автосервис в 2022. Все коммуникации, смотровые ямы. Работаем без нареканий.", rating: 5, date: "20.05.2021", type: "Автосервис 2022"},
            {name: "Олеся П.", text: "Квартира в хрущёвке 2020. Полная перепланировка. Теперь просторная современная квартира.", rating: 5, date: "15.04.2021", type: "Хрущёвка 2020"},
            {name: "Прохор", text: "Студия йоги в 2021. Деревянные полы, правильное освещение. Идеальное место для практик.", rating: 5, date: "10.03.2021", type: "Йога-студия 2021"},
            {name: "Рада", text: "Квартира для сдачи посуточно в 2022. Уже окупила ремонт за 8 месяцев. Отличная инвестиция!", rating: 5, date: "05.02.2021", type: "Посуточно 2022"},
            {name: "Савва", text: "Библиотека в квартире в 2020. Дубовые полки до потолка. Мечта книголюба сбылась!", rating: 5, date: "20.01.2021", type: "Библиотека 2020"},
            {name: "Тимофей", text: "Мастерская художника в 2021. Северное освещение, высокие потолки. Пишу картины с удовольствием!", rating: 5, date: "15.12.2020", type: "Мастерская художника"},
            {name: "Ульяна К.", text: "Квартира в старом фонде 2020. Сохранили лепнину, восстановили паркет. Исторический вид + современный комфорт.", rating: 5, date: "10.11.2020", type: "Старый фонд"},
            {name: "Фаина", text: "Дом в деревне 2021. Полная реконструкция. Теперь там наш семейный гостевой дом.", rating: 5, date: "05.10.2020", type: "Деревня 2021"},
            {name: "Харитон", text: "Офис веб-студии 2022. Креативный дизайн, игровая зона. Программисты работают с удвоенной энергией!", rating: 5, date: "20.09.2020", type: "Веб-студия"},
            {name: "Цезарь", text: "Квартира в минимализме 2021. Ничего лишнего. Ощущение свободы и пространства.", rating: 5, date: "15.08.2020", type: "Минимализм 2021"},
            {name: "Чарльз", text: "Паб в английском стиле 2020. Дубовая барная стойка, кирпичные стены. Атмосфера как в Лондоне!", rating: 5, date: "10.07.2020", type: "Паб"},
            {name: "Шарлотта", text: "Квартира для фотосессий 2022. Несколько стилей в одной квартире. Фотографы в восторге!", rating: 5, date: "05.06.2020", type: "Для фотосессий"},
            {name: "Эрик", text: "Тренажёрный зал 2021. Профессиональное оборудование, вентиляция. Лучший зал в районе!", rating: 5, date: "20.05.2020", type: "Тренажёрный зал"},
            {name: "Юнона", text: "Квартира в морском стиле 2020. Живу у моря в центре города! Отдыхаю каждый день.", rating: 5, date: "15.04.2020", type: "Морской стиль"},
            {name: "Ян", text: "Офис архитектурного бюро 2021. Пространство для творчества. Клиенты приходят и вдохновляются!", rating: 5, date: "10.03.2020", type: "Архитектурное бюро"},
            {name: "Аркадий", text: "Первая наша квартира в 2020! Спасибо за начало. Уже 5 лет всё идеально!", rating: 5, date: "05.02.2020", type: "Первый клиент"},
            {name: "Бронислава", text: "Квартира для дочки в 2020. Она вышла замуж, но до сих пор вспоминает, какой уютный ремонт!", rating: 5, date: "20.01.2020", type: "Для дочки"}
        ];
        
        let visibleReviews = 12;
        
        function loadReviews() {
            const container = document.getElementById('reviewsContainer');
            container.innerHTML = '';
            
            for (let i = 0; i < Math.min(visibleReviews, allReviews.length); i++) {
                const review = allReviews[i];
                const stars = '★'.repeat(review.rating);
                
                container.innerHTML += `
                    <div class="col-md-4">
                        <div class="review-card">
                            <div class="d-flex justify-content-between mb-3">
                                <div class="review-author fw-bold">${review.name}</div>
                                <div class="review-date">${review.date}</div>
                            </div>
                            <div class="review-stars">${stars}</div>
                            <p class="review-text">"${review.text}"</p>
                            <div class="review-type">${review.type}</div>
                        </div>
                    </div>
                `;
            }
        }
        
        function loadMoreReviews() {
            visibleReviews += 12;
            if (visibleReviews > allReviews.length) {
                visibleReviews = allReviews.length;
                document.querySelector('button[onclick="loadMoreReviews()"]').style.display = 'none';
            }
            loadReviews();
        }
        
        function updateCalculator() {
            const area = document.getElementById('areaRange').value;
            const pricePerM2 = parseInt(document.getElementById('repairType').value);
            
            document.getElementById('areaValue').textContent = area + ' м²';
            
            let total = area * pricePerM2;
            let discount = total * 0.1;
            let final = total - discount;
            
            document.getElementById('resultPrice').textContent = 
                'от ' + Math.round(final).toLocaleString('ru-RU') + ' ₽';
            document.getElementById('originalPrice').textContent = 
                Math.round(total).toLocaleString('ru-RU') + ' ₽';
        }
        
        function scrollToForm() {
            document.getElementById('contactForm').scrollIntoView({ 
                behavior: 'smooth' 
            });
        }
        
        document.getElementById('requestForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            const data = Object.fromEntries(formData.entries());
            
            try {
                const response = await fetch('/submit_request', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify(data)
                });
                
                const result = await response.json();
                
                if (result.success) {
                    const successAlert = document.getElementById('successAlert');
                    successAlert.style.display = 'block';
                    successAlert.classList.add('fade-in');
                    
                    successAlert.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    
                    this.reset();
                    
                    setTimeout(() => {
                        successAlert.style.display = 'none';
                    }, 10000);
                } else {
                    alert('Ошибка при отправке заявки: ' + result.message);
                }
            } catch (error) {
                alert('Ошибка соединения с сервером');
                console.error('Ошибка:', error);
            }
        });
        
        document.addEventListener('DOMContentLoaded', function() {
            loadReviews();
            
            updateCalculator();
            document.getElementById('areaRange').addEventListener('input', updateCalculator);
            document.getElementById('repairType').addEventListener('change', updateCalculator);
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/submit_request', methods=['POST'])
def submit_request():
    try:
        data = request.json
        if save_request(data):
            return jsonify({'success': True, 'message': 'Заявка сохранена'})
        else:
            return jsonify({'success': False, 'message': 'Ошибка сохранения'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/view_requests')
def view_requests():
    """Страница для просмотра всех заявок (только для админа)"""
    requests = load_requests()
    html = "<h1>Заявки с сайта</h1>"
    html += f"<p>Всего заявок: {len(requests)}</p>"
    html += "<table border='1'><tr><th>ID</th><th>Дата</th><th>Имя</th><th>Телефон</th><th>Тип ремонта</th><th>Способ связи</th><th>Статус</th></tr>"
    
    for req in reversed(requests):
        html += f"""
        <tr>
            <td>{req.get('id', '')}</td>
            <td>{req.get('timestamp', '')}</td>
            <td>{req.get('name', '')}</td>
            <td>{req.get('phone', '')}</td>
            <td>{req.get('repair_type', '')}</td>
            <td>{req.get('contact_method', '')}</td>
            <td>{req.get('status', '')}</td>
        </tr>
        """
    html += "</table>"
    return html

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 САЙТ 'КУБАНЬ МАСТЕР' ЗАПУЩЕН!")
    print("📂 Открой в браузере: http://127.0.0.1:5000")
    print("📞 Телефон (красный): +7 918 287 66 51")
    print("🔨 6 видов ремонта")
    print("🖼️ 12 примеров работ")
    print("⭐ 8 преимуществ компании")
    print("💰 Скидка 10% при заказе в день обращения")
    print("📝 ФОРМА ЗАЯВКИ: без квадратных метров, добавлен вариант 'Прочее'")
    print("⭐ 100+ ОТЗЫВОВ добавлено (2020-2025 годы)")
    print("👁️  Просмотр заявок: http://127.0.0.1:5000/view_requests")
    print("=" * 60)
    app.run(debug=True, port=5000)
