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
        stock TEXT,
        autor TEXT
)
        """)

conexion.commit()


base_url = 'http://books.toscrape.com/catalogue/page-'
total_paginas = 50

for i in range(1, total_paginas + 1):
    try:
        url= f"{base_url}{i}.html"
        respuestas = requests.get(url, timeout= 10)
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
                
                autor = "Autor desconocido"
                if respuesta_api.status_code == 200:
                    datos = respuesta_api.json()
                    if "items" in datos:
                        informacion = datos["items"][0]["volumeInfo"]
                        autor = ", ".join(informacion.get("authors", ["Autor no encontrado"]))
                    
                
                print(f"{nombre_libro} - Raking: {raking} - Precio: {precio} - Stock: {stock} - Autor: {autor}")
                
                cursor.execute("""
                INSERT INTO libros(titulo, raking, precio, stock, autor)
                VALUES (?, ?, ?, ?, ?)
                """, (nombre_libro, raking, precio, stock, autor))

                conexion.commit()
            except Exception as e_libro:
                print("Erro a l procesar libro")
                continue

    except Exception as e_pagina:
        print("Erro en la pagina")
        continue

conexion.close()
    