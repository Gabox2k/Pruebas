import requests
from bs4 import BeautifulSoup
import sqlite3
from urllib.parse import urljoin


conexion= sqlite3.connect("libros.db")
cursor = conexion.cursor()

cursor.execute("""
    Create Table IF NOT EXISTS libros(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        raking TEXT,
        precio TEXT,
        stock TEXT
)
        """)

cursor.execute("""
    CREATE TABLE IF NOT EXISTS autores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT UNIQUE
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS libros_autores(
        libro_id INTEGER,
        autor_id,
        FOREIGN KEY (libro_id) REFERENCES libros (id),
        FOREIGN KEY (autor_id) REFERENCES autores(id),
        PRIMARY KEY (libro_id, autor_id)
    )
""")


cursor.execute("CREATE INDEX IF NOT EXISTS idx_titulo ON libros(titulo)")
conexion.commit()


base_url = 'http://books.toscrape.com/catalogue/page-'
total_paginas = 50

for i in range(1, total_paginas + 1):
    try:
        url= f"{base_url}{i}.html"
        respuestas = requests.get(url, timeout= 30)
        respuestas.encoding= 'utf-8'

        if respuestas.status_code == 200:
            soup = BeautifulSoup(respuestas.text, 'html.parser')
            
            libros = soup.find_all('article', class_= 'product_pod')
        
        for libro in libros:
            try:
                nombre_libro = libro.h3.a['title']
                raking_clase = libro.find('p', class_ = 'star-rating')['class']
                precio = libro.find('p', class_= 'price_color').get_text(strip=True)
                stock= libro.find('p', class_= 'instock availability').get_text(strip=True)
                
                raking= raking_clase[1]
                
                url_api = f"https://www.googleapis.com/books/v1/volumes?q=intitle:{nombre_libro}"
                respuesta_api = requests.get(url_api)
                
                autores = ["Autor desconocido"]
                if respuesta_api.status_code == 200:
                    datos = respuesta_api.json()
                    if "items" in datos:
                        informacion = datos["items"][0]["volumeInfo"]
                        autores = informacion.get("authors", ["Autor no encontrado"])
                        
                cursor.execute("""
                INSERT INTO libros(titulo, raking, precio, stock)
                VALUES (?, ?, ?, ?)
                """, (nombre_libro, raking, precio, stock))
                libro_id = cursor.lastrowid
                
                for autor in autores:
                    cursor.execute("INSERT OR IGNORE INTO autores(nombre) VALUES (?)", (autor,))
                    cursor.execute("SELECT id from autores WHERE nombre = ?", (autor,))
                    autor_id = cursor.fetchone()[0]
                    
                    cursor.execute("""
                        INSERT OR IGNORE INTO libros_autores(libro_id, autor_id)
                        VALUES(?, ?)
                    """, (libro_id, autor_id))
                    
                conexion.commit()
                
                print(f"{nombre_libro} - Raking: {raking} - Precio: {precio} - Stock: {stock} - Autores: {', '.join(autores)}")
                
            except Exception as e_libro:
                print("Erro a l procesar libro")
                continue

    except Exception as e_pagina:
        print("Erro en la pagina")
        continue

conexion.close()
    