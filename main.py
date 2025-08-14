class Program:
    pass
class Libro:
    def __init__(self, codigo_unico, titulo, autor, anio_publicacion, ):
        self.codigo_unico=codigo_unico
        self.titulo=titulo
        self.autor=autor
        self.anio_publicacion=anio_publicacion
    def mostrar_libro(self):
        print(f"Codigo Libro: {self.codigo_unico}, Titulo: {self.titulo}, Autor: {self.autor}, Año de publicacion: {self.anio_publicacion}")
class Usuario:
    def __init__(self, carnet, nombre, carrera):
        self.carnet=carnet
        self.nombre=nombre
        self.carrera=carrera
    def mostrar_usuario(self):
        print(f"Carnet: {self.carnet}, Nombre: {self.nombre}, Carrera: {self.carrera}")
class manejo_libros:
    def __init__(self):
        self.libros={}
    def agregar_libro(self):
        try:
            codigo = int(input("Ingrese codigo de libro: "))
            if codigo in self.libros.keys():
                print("\nCodigo ya utilizado, intente de nuevo...")
                return
            titulo = input("Ingrese titulo de libro: ")
            autor = input("Ingrese autor del libro: ")
            anio_publicacion = int(input("Ingrese año de publicacion: "))
            self.libros[codigo] = Libro(codigo, titulo, autor, anio_publicacion)
        except ValueError:
            print("Error, el año debe ser ingresado en numeros enteros...")


class manejo_usuarios:
    def __init__(self):
        self.usuarios={}
    def agregar_usuario(self):
        try:
            carnet = input("Ingrese carnet del estudiante: ")
            if carnet in self.usuarios.keys():
                print("\nCarnet ya registrado, intente de nuevo...")
                return
            nombre=input("Ingrese nombre: ")
            carrera=input("Ingrese Carrera")
            self.usuarios[carnet]=Usuario(carnet, nombre, carrera)
        except:
            print("Error, intente de nuevo...")
from datetime import datetime, timedelta
class prestamo_libros:
    def __init__(self, manejo_libros, manejo_ususarios):
        self.manejo_libros=manejo_libros
        self.manejo_usuarios=manejo_ususarios
        self.prestamos={}
    def registrar_prestamo(self):
        carnet=input("Ingrese el carnet del usuario: ")
        if carnet not in self.manejo_usuarios.usuarios:
            print("Carnet no encontrado, intente de nuevo...")
            return
        codigo=int(input("Ingrese el codigo del libro: "))
        if codigo not in self.manejo_libros.libros:
            print("Libro no encontrado, intente de nuevo...")
            return
        if codigo in self.prestamos:
            print("Libro ya prestado...")
            return
        fecha_prestamo=datetime.now()
        plazo=int(input("Ingrese cuantos dias desea prestar el libro (max 15):"))
        fecha_devolucion=fecha_prestamo+timedelta(days=plazo)
        self.prestamos[codigo]={"usuario":self.manejo_usuarios.usuario[carnet], "lilbro":self.manejo_libros.libros[codigo], "fecha_prestamo":fecha_prestamo, "fecha_devolucion": fecha_devolucion}
        print(f"Libro {self.manejo_libros.libros[codigo].titulo} prestado a: {self.manejo_usuarios.usuarios[carnet].nombre}")

