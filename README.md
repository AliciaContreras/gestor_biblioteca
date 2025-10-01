Gestor de Biblioteca con POO

Este proyecto es un sistema de gestión de biblioteca desarrollado en Python, aplicando el paradigma de Programación Orientada a Objetos (POO). La aplicación de consola administra una colección de libros físicos y digitales, gestiona préstamos y asegura la persistencia de los datos mediante la lectura y escritura en el archivo biblioteca.txt.
Diseño Orientado a Objetos y Cumplimiento de Requisitos

El diseño del sistema se basa en los principios de la POO para cumplir con todos los objetivos de la evaluación:

    Encapsulamiento (Clase Libro): La clase base Libro encapsula los atributos (título, autor, año, estado). El acceso y la modificación se controlan a través de getters y setters que incluyen lógica de validación para garantizar la integridad de los datos.

    Herencia y Polimorfismo (Clase LibroDigital): La clase LibroDigital hereda de Libro, reutilizando su funcionalidad y añadiendo el atributo específico formato. El polimorfismo se demuestra al sobrescribir el método __str__ para ofrecer una representación textual personalizada que incluye el formato digital.

    Composición y Abstracción (Clase Biblioteca): La clase Biblioteca demuestra la composición al contener y gestionar una lista de objetos Libro y LibroDigital. Actúa como una interfaz de abstracción, ocultando la complejidad del manejo de la colección y las operaciones de archivo al usuario final.

El proyecto cumple con el 100% de los requisitos solicitados, incluyendo el manejo de excepciones, la persistencia de datos, el uso correcto de los modos de archivo (r/w) y la entrega de un diagrama de clases que ilustra la arquitectura del sistema.
Instrucciones de Uso

    (Opcional) Para generar un archivo biblioteca.txt con datos de ejemplo, ejecute:
   
python generar_biblioteca_inicial.py


Para iniciar el programa principal, ejecute:
code Sh
       
    python main.py


