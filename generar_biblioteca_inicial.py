# generar_biblioteca_inicial.py

def crear_archivo_biblioteca():
    """
    Genera un archivo 'biblioteca.txt' con datos de ejemplo completos,
    listo para ser cargado por la aplicación principal.
    """
    
    libros_fisicos = [
        {"titulo": "1984", "autor": "George Orwell", "año": 1949, "estado": "Disponible"},
        {"titulo": "Un mundo feliz", "autor": "Aldous Huxley", "año": 1932, "estado": "Disponible"},
        {"titulo": "Fahrenheit 451", "autor": "Ray Bradbury", "año": 1953, "estado": "Disponible"},
        {"titulo": "La máquina del tiempo", "autor": "H.G. Wells", "año": 1895, "estado": "Disponible"},
        {"titulo": "La guerra de los mundos", "autor": "H.G. Wells", "año": 1898, "estado": "Disponible"},
        {"titulo": "Fundación", "autor": "Isaac Asimov", "año": 1951, "estado": "Disponible"},
        {"titulo": "Yo, robot", "autor": "Isaac Asimov", "año": 1950, "estado": "Prestado"},
        {"titulo": "Viaje al centro de la Tierra", "autor": "Julio Verne", "año": 1864, "estado": "Disponible"},
        {"titulo": "20,000 leguas de viaje submarino", "autor": "Julio Verne", "año": 1870, "estado": "Disponible"},
        {"titulo": "La vuelta al mundo en 80 días", "autor": "Julio Verne", "año": 1872, "estado": "Prestado"},
        {"titulo": "Rebelión en la granja", "autor": "George Orwell", "año": 1945, "estado": "Disponible"},
        {"titulo": "Crónicas marcianas", "autor": "Ray Bradbury", "año": 1950, "estado": "Disponible"},
        {"titulo": "El fin de la eternidad", "autor": "Isaac Asimov", "año": 1955, "estado": "Disponible"},
        {"titulo": "La isla del Dr. Moreau", "autor": "H.G. Wells", "año": 1896, "estado": "Disponible"},
        {"titulo": "De la Tierra a la Luna", "autor": "Julio Verne", "año": 1865, "estado": "Disponible"},
        {"titulo": "Los desposeídos", "autor": "Ursula K. Le Guin", "año": 1974, "estado": "Disponible"},
        {"titulo": "El hombre invisible", "autor": "H.G. Wells", "año": 1897, "estado": "Disponible"},
        {"titulo": "El juego de Ender", "autor": "Orson Scott Card", "año": 1985, "estado": "Disponible"},
        {"titulo": "Dune", "autor": "Frank Herbert", "año": 1965, "estado": "Disponible"},
        {"titulo": "Guía del autoestopista galáctico", "autor": "Douglas Adams", "año": 1979, "estado": "Disponible"}
    ]

    libros_digitales = [
        {"titulo": "Química", "autor": "Raymond Chang", "año": 2021, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Principios de Bioquímica", "autor": "David L. Nelson, Michael M. Cox", "año": 2021, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Clean Code", "autor": "Robert C. Martin", "año": 2008, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Design Patterns", "autor": "Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides", "año": 1994, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Introduction to Algorithms", "autor": "Thomas H. Cormen", "año": 2009, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Física Universitaria", "autor": "Sears y Zemansky", "año": 2020, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Python Crash Course", "autor": "Eric Matthes", "año": 2019, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Cálculo de una variable", "autor": "James Stewart", "año": 2017, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Estructuras de datos y algoritmos", "autor": "Mark Allen Weiss", "año": 2017, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "The Pragmatic Programmer", "autor": "Andrew Hunt, David Thomas", "año": 2019, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Química Orgánica", "autor": "John McMurry", "año": 2020, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Física para la Ciencia y la Tecnología", "autor": "Paul A. Tipler", "año": 2013, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "JavaScript: The Good Parts", "autor": "Douglas Crockford", "año": 2008, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Biología Molecular de la Célula", "autor": "Bruce Alberts", "año": 2019, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Clean Architecture", "autor": "Robert C. Martin", "año": 2017, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Física Conceptual", "autor": "Paul G. Hewitt", "año": 2015, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Head First Design Patterns", "autor": "Eric Freeman, Elisabeth Robson", "año": 2020, "formato": "ePUB", "estado": "Disponible"},
        {"titulo": "Biología de Campbell", "autor": "Lisa A. Urry", "año": 2020, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "The Linux Command Line", "autor": "William Shotts", "año": 2019, "formato": "PDF", "estado": "Disponible"},
        {"titulo": "Química Cuántica", "autor": "Ira N. Levine", "año": 2013, "formato": "PDF", "estado": "Disponible"}
    ]

    nombre_archivo = "biblioteca.txt"
    try:
        with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
            for libro in libros_fisicos:
                archivo.write(f"Fisico;{libro['titulo']};{libro['autor']};{libro['año']};{libro['estado']}\n")
            for libro in libros_digitales:
                archivo.write(f"Digital;{libro['titulo']};{libro['autor']};{libro['año']};{libro['formato']};{libro['estado']}\n")
        
        total = len(libros_fisicos) + len(libros_digitales)
        print(f"Archivo '{nombre_archivo}' creado exitosamente con {total} libros.")
    except IOError as e:
        print(f"Error al escribir en el archivo: {e}")

if __name__ == "__main__":
    crear_archivo_biblioteca()