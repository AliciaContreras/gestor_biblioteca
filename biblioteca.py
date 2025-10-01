from typing import List, Union
from libro import Libro
from libro_digital import LibroDigital

class Biblioteca:
    def __init__(self) -> None:
        self.catalogo: List[Union[Libro, LibroDigital]] = []

    def agregar_libro(self, libro: Union[Libro, LibroDigital]) -> None:
        for libro_existente in self.catalogo:
            if libro_existente.get_titulo().lower() == libro.get_titulo().lower():
                raise ValueError(f"Ya existe un libro con el título '{libro.get_titulo()}'.")
        self.catalogo.append(libro)

    def buscar_por_titulo(self, titulo: str) -> List[Union[Libro, LibroDigital]]:
        if not titulo or not titulo.strip(): return []
        busqueda = titulo.strip().lower()
        return [libro for libro in self.catalogo if busqueda in libro.get_titulo().lower()]

    def prestar_libro(self, libro_a_prestar: Libro) -> str:
        if isinstance(libro_a_prestar, LibroDigital):
            raise TypeError("Error: Los libros digitales no se pueden prestar.")
        if libro_a_prestar.get_estado() == "Disponible":
            libro_a_prestar.set_estado("Prestado")
            return f"Libro '{libro_a_prestar.get_titulo()}' ha sido prestado."
        raise ValueError("El libro ya se encuentra prestado.")

    def devolver_libro(self, libro_a_devolver: Libro) -> str:
        if isinstance(libro_a_devolver, LibroDigital):
             raise TypeError("Error: Los libros digitales no necesitan ser devueltos.")
        if libro_a_devolver.get_estado() == "Prestado":
            libro_a_devolver.set_estado("Disponible")
            return f"Libro '{libro_a_devolver.get_titulo()}' ha sido devuelto."
        raise ValueError("El libro no estaba prestado.")
        
    def eliminar_libro(self, libro_a_eliminar: Libro) -> None:
        self.catalogo.remove(libro_a_eliminar)

    def listar_libros(self) -> None:
        if not self.catalogo:
            print("\nLa biblioteca está vacía.")
            return
        
        fisicos = [lib for lib in self.catalogo if not isinstance(lib, LibroDigital)]
        digitales = [lib for lib in self.catalogo if isinstance(lib, LibroDigital)]
        
        print("\n--- LIBROS FÍSICOS ---")
        if not fisicos: print("No hay libros físicos en la biblioteca.")
        else:
            for i, libro in enumerate(fisicos, 1): print(f"{i}. {libro}")
        
        print("\n--- LIBROS DIGITALES ---")
        if not digitales: print("No hay libros digitales en la biblioteca.")
        else:
            for i, libro in enumerate(digitales, 1): print(f"{i}. {libro}")

    def guardar_en_archivo(self, archivo: str = "biblioteca.txt") -> None:
        with open(archivo, 'w', encoding='utf-8') as f:
            for libro in self.catalogo:
                if isinstance(libro, LibroDigital):
                    f.write(f"Digital;{libro.get_titulo()};{libro.get_autor()};{libro.get_año()};{libro.get_formato()};{libro.get_estado()}\n")
                else:
                    f.write(f"Fisico;{libro.get_titulo()};{libro.get_autor()};{libro.get_año()};{libro.get_estado()}\n")

    def cargar_desde_archivo(self, archivo: str = "biblioteca.txt") -> None:
        self.catalogo = []
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                for num_linea, linea in enumerate(f, 1):
                    linea_limpia = linea.strip()
                    if not linea_limpia: continue
                    partes = [p.strip() for p in linea_limpia.split(';')]
                    
                    try:
                        tipo = partes[0]
                        if tipo == "Digital" and len(partes) == 6:
                            self.catalogo.append(LibroDigital(partes[1], partes[2], int(partes[3]), partes[4], partes[5]))
                        elif tipo == "Fisico" and len(partes) == 5:
                            self.catalogo.append(Libro(partes[1], partes[2], int(partes[3]), partes[4]))
                        else:
                            print(f"Advertencia (Línea {num_linea}): Formato no reconocido, se omite línea.")
                    except (ValueError, IndexError) as e:
                        print(f"Advertencia (Línea {num_linea}): Datos corruptos, se omite libro. Error: {e}")
        except FileNotFoundError: pass 
        except Exception as e: print(f"Error crítico al leer el archivo '{archivo}': {e}")