import os
import uuid
from PIL import Image, ImageDraw
import random
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Painting

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAINTINGS_DIR = os.path.join(BASE_DIR, "paintings")

def save_uploaded_file(upload_file):
    os.makedirs(PAINTINGS_DIR, exist_ok=True)
    
    file_extension = os.path.splitext(upload_file.filename)[1]
    unique_filename = f"{uuid.uuid4().hex}{file_extension}"
    file_path = os.path.join(PAINTINGS_DIR, unique_filename)
    
    with open(file_path, "wb") as buffer:
        content = upload_file.file.read()
        buffer.write(content)
    
    return unique_filename

def delete_image_file(filename):
    file_path = os.path.join(PAINTINGS_DIR, filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        return True
    return False

def create_sample_paintings():
    sample_paintings = [
        ("Сотворение Адама", "Микеланджело Буонарроти", 1512, 
         "Фреска на потолке Сикстинской капеллы, изображающая момент сотворения человека Богом."),
        
        ("Черный квадрат", "Казимир Малевич", 1915, 
         "Знаковое произведение русского авангарда, положившее начало супрематизму."),
        
        ("Поцелуй", "Густав Климт", 1908, 
         "Золотой период творчества Климта. Картина изображает влюбленную пару в страстном объятии."),
        
        ("Три богатыря", "Виктор Васнецов", 1898, 
         "Знаменитая картина-былина, изображающая трех русских богатырей на страже русских земель."),
        
        ("Утро в сосновом лесу", "Иван Шишкин", 1889, 
         "Классический пейзаж с медвежатами на фоне утреннего соснового бора."),
        
        ("Девятый вал", "Иван Айвазовский", 1850, 
         "Грандиозное морское сражение людей со стихией после кораблекрушения."),
        
        ("Запорожцы пишут письмо турецкому султану", "Илья Репин", 1891, 
         "Монументальное полотно, изображающее запорожских казаков, сочиняющих ответ турецкому султану."),
        
        ("Иван Грозный и сын его Иван", "Илья Репин", 1885, 
         "Трагическая сцена, где царь Иван Грозный в приступе гнева смертельно ранит своего сына."),
        
        ("Боярыня Морозова", "Василий Суриков", 1887, 
         "Грандиозное историческое полотно, изображающее раскол в русской православной церкви."),
        
        ("Купание красного коня", "Кузьма Петров-Водкин", 1912, 
         "Символическое полотно, ставшее символом русской живописи начала XX века.")
    ]
    
    db = SessionLocal()
    existing_count = db.query(Painting).count()
    
    if existing_count == 0:
        color_palettes = [
            [(44, 62, 80), (52, 73, 94)], [(231, 76, 60), (192, 57, 43)],
            [(241, 196, 15), (243, 156, 18)], [(46, 204, 113), (39, 174, 96)],
            [(155, 89, 182), (142, 68, 173)], [(52, 152, 219), (41, 128, 185)],
            [(230, 126, 34), (211, 84, 0)], [(26, 188, 156), (22, 160, 133)],
            [(149, 165, 166), (127, 140, 141)], [(255, 99, 132), (255, 159, 64)]
        ]
        
        os.makedirs(PAINTINGS_DIR, exist_ok=True)
        
        for i, (title, artist, year, description) in enumerate(sample_paintings):
            colors = color_palettes[i % len(color_palettes)]
            img = Image.new('RGB', (600, 450))
            draw = ImageDraw.Draw(img)
            
            for y in range(450):
                ratio = y / 450
                r = int(colors[0][0] * (1 - ratio) + colors[1][0] * ratio)
                g = int(colors[0][1] * (1 - ratio) + colors[1][1] * ratio)
                b = int(colors[0][2] * (1 - ratio) + colors[1][2] * ratio)
                draw.line([(0, y), (600, y)], fill=(r, g, b))
            
            for _ in range(random.randint(5, 15)):
                x1 = random.randint(50, 550)
                y1 = random.randint(50, 400)
                x2 = x1 + random.randint(20, 100)
                y2 = y1 + random.randint(20, 100)
                draw.rectangle([x1, y1, x2, y2], outline=(255, 255, 255, 100), width=random.randint(1, 3))
            
            draw.text((300, 180), title, fill=(255, 255, 255), anchor='mm')
            draw.text((300, 220), artist, fill=(255, 215, 0), anchor='mm')
            draw.text((300, 250), str(year), fill=(255, 255, 255), anchor='mm')
            
            short_desc = description[:50] + "..." if len(description) > 50 else description
            draw.text((300, 290), short_desc, fill=(200, 200, 200), anchor='mm')
            
            filename = f"sample_{i+1}.jpg"
            filepath = os.path.join(PAINTINGS_DIR, filename)
            img.save(filepath, quality=95)
            
            painting = Painting(
                title=title,
                artist=artist,
                year=year,
                description=description,
                image_filename=filename
            )
            db.add(painting)
        
        db.commit()
    
    db.close()