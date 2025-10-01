# libro.py
class Libro:
    def __init__(self, titulo, autor, año, estado="Disponible"):
        if not isinstance(titulo, str) or not titulo.strip():
            raise ValueError("El título no puede estar vacío")
        if not isinstance(autor, str) or not autor.strip():
            raise ValueError("El autor no puede estar vacío")
        if not isinstance(año, int) or año <= 0:
            raise ValueError("El año debe ser un número positivo")
        
        self._titulo = titulo.strip()
        self._autor = autor.strip()
        self._año = año
        self.set_estado(estado)

    def get_titulo(self): return self._titulo
    def get_autor(self): return self._autor
    def get_año(self): return self._año
    def get_estado(self): return self._estado
    
    def set_titulo(self, titulo): self._titulo = titulo.strip()
    def set_autor(self, autor): self._autor = autor.strip()
    def set_año(self, año): self._año = año
    
    def set_estado(self, estado):
        estados_validos = ["Disponible", "Prestado"]
        if estado.capitalize() not in estados_validos:
            raise ValueError("El estado debe ser 'Disponible' o 'Prestado'")
        self._estado = estado.capitalize()
    
    def __str__(self):
        return f"'{self.get_titulo()}' por {self.get_autor()} ({self.get_año()}) - Estado: {self.get_estado()}"