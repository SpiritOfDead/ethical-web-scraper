"""
Web Scraper Ético - Extracción de Promociones
Autor: Juan Sandoval
Descripción: Este script extrae títulos y precios de productos desde una web pública de práctica (books.toscrape.com)
para demostrar habilidades de scraping y estructuración de datos en Python.
"""

import requests
from bs4 import BeautifulSoup
import csv

# URL pública para pruebas
URL = "https://books.toscrape.com/"
response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

with open("promociones.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Título", "Precio"])

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        writer.writerow([title, price])

print("Datos guardados en promociones.csv correctamente.")
