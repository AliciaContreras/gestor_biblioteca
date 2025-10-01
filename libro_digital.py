# libro_digital.py
from libro import Libro

class LibroDigital(Libro):
    def __init__(self, titulo, autor, año, formato, estado="Disponible"):
        super().__init__(titulo, autor, año, estado)
        self._formato = self._validar_y_formatear_formato(formato)

    def _validar_y_formatear_formato(self, formato):
        formatos_validos = ["PDF", "EPUB", "MOBI", "AZW"]
        if formato.upper() not in formatos_validos:
            raise ValueError(f"Formato no soportado. Use uno de: {', '.join(formatos_validos)}")
        return formato.upper()

    def get_formato(self): return self._formato
    def set_formato(self, formato): self._formato = self._validar_y_formatear_formato(formato)

    def __str__(self):
        return f"[Digital] '{self.get_titulo()}' por {self.get_autor()} ({self.get_año()}) [Formato: {self.get_formato()}] - Estado: {self.get_estado()}"