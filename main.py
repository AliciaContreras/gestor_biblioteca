# main.py
import os
from biblioteca import Biblioteca, Libro, LibroDigital

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    print("\n--- Gestor de Biblioteca ---")
    print("1. Agregar libro")
    print("2. Eliminar libro")
    print("3. Ver todos los libros")
    print("4. Buscar libro")
    print("5. Marcar libro como prestado")
    print("6. Devolver libro")
    print("7. Salir")
    print("-" * 28)

def seleccionar_libro(biblioteca, mensaje_prompt, filtro=None):
    titulo = input(mensaje_prompt).strip()
    if not titulo: return None
    resultados = biblioteca.buscar_por_titulo(titulo)
    if filtro: resultados = [libro for libro in resultados if filtro(libro)]

    if not resultados:
        print("No se encontraron libros que coincidan.")
        return None
    if len(resultados) == 1: return resultados[0]
    
    print("\nSe encontraron múltiples coincidencias, por favor seleccione una:")
    for i, libro in enumerate(resultados, 1): print(f"{i}. {libro}")
    
    while True:
        try:
            opcion = int(input(f"Seleccione el número (1-{len(resultados)}), 0 para cancelar: "))
            if 0 < opcion <= len(resultados): return resultados[opcion - 1]
            if opcion == 0: return None
            print("Número fuera de rango.")
        except ValueError: print("Por favor, ingrese un número válido.")

def agregar_libro(biblioteca):
    print("\n--- Agregar Libro ---")
    try:
        titulo = input("Título: ").strip()
        autor = input("Autor: ").strip()
        año = int(input("Año de publicación: ").strip())
        tipo = input("¿El libro es Físico (f) o Digital (d)?: ").strip().lower()

        if tipo == 'd': libro = LibroDigital(titulo, autor, año, input("Formato (PDF, ePUB, etc.): ").strip())
        elif tipo == 'f': libro = Libro(titulo, autor, año)
        else:
            print("Tipo no válido. Operación cancelada."); return
        
        biblioteca.agregar_libro(libro)
        print(f"\n¡Libro '{titulo}' agregado exitosamente!")
    except (ValueError, TypeError) as e: print(f"\nError al agregar el libro: {e}")

def eliminar_libro(biblioteca):
    print("\n--- Eliminar Libro ---")
    libro = seleccionar_libro(biblioteca, "Ingrese el título del libro a eliminar: ")
    if libro:
        if input(f"¿Seguro que desea eliminar '{libro.get_titulo()}'? (s/n): ").lower() == 's':
            biblioteca.eliminar_libro(libro)
            print("Libro eliminado.")
        else: print("Eliminación cancelada.")

def prestar_libro(biblioteca):
    print("\n--- Prestar Libro ---")
    filtro = lambda libro: not isinstance(libro, LibroDigital) and libro.get_estado() == "Disponible"
    libro = seleccionar_libro(biblioteca, "Ingrese el título del libro a prestar: ", filtro)
    if libro:
        try: print(biblioteca.prestar_libro(libro))
        except (ValueError, TypeError) as e: print(f"Error: {e}")

def devolver_libro(biblioteca):
    print("\n--- Devolver Libro ---")
    filtro = lambda libro: not isinstance(libro, LibroDigital) and libro.get_estado() == "Prestado"
    libro = seleccionar_libro(biblioteca, "Ingrese el título del libro a devolver: ", filtro)
    if libro:
        try: print(biblioteca.devolver_libro(libro))
        except (ValueError, TypeError) as e: print(f"Error: {e}")

def buscar_libro(biblioteca):
    print("\n--- Buscar Libro ---")
    titulo = input("Ingrese el título a buscar: ").strip()
    resultados = biblioteca.buscar_por_titulo(titulo)
    if not resultados: print("No se encontraron libros con ese título.")
    else:
        print(f"\nSe encontraron {len(resultados)} resultados:")
        for libro in resultados: print(f"- {libro}")

def main():
    nombre_archivo = "biblioteca.txt"
    biblioteca = Biblioteca()
    
    limpiar_pantalla()
    print("Cargando biblioteca...")
    biblioteca.cargar_desde_archivo(nombre_archivo)
    print("¡Bienvenido al Gestor de Biblioteca!")
    
    acciones = {
        "1": agregar_libro, "2": eliminar_libro, "3": lambda b: b.listar_libros(),
        "4": buscar_libro, "5": prestar_libro, "6": devolver_libro
    }
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()
        
        if opcion in acciones:
            acciones[opcion](biblioteca)
        elif opcion == "7":
            if input("¿Guardar cambios antes de salir? (s/n): ").lower() == 's':
                biblioteca.guardar_en_archivo(nombre_archivo)
                print("Cambios guardados. ¡Adiós!")
            else: print("Saliendo sin guardar. ¡Adiós!")
            break
        else: print("Opción no válida.")
        
        input("\nPresione Enter para continuar...")
        limpiar_pantalla()

if __name__ == "__main__":
    main()