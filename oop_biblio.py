"""este es un sist de bibliteca busca org el prestamo
   si estay el usuario
  el isbn es un cod de libros internacional"""

class Libro:
 def __init__(self,titulo,autor,isbn, editorial, año_pub):
  self.titulo= titulo
  self.autor= autor
  self.isbn= isbn
  self.editorial = editorial
  self.año_pub= año_pub
  self.disp= True

"""mustra la info del libro"""
 def mostrar_info(self):
  return f"{self.titulo} por {self.autor}, ISBN{self.isbn}"

"""muestra disponibilidad true si esta false sino"""

 def act_disp (self,disp):
  self.disp = disp
  estado = "disp" if disp else "no disponible"
  print(f"El libro {self.titulo} esta {estado}")

"""muestra info del usuario para saber q libros le prestamos

 [] es la lista los pone en lista
"""
class Usuario:
  def __init__(self,id_usuario, nombre, email):
  self.id_usuario= id_usuario
  self.nombre= nombre
  self.email= email
  self.libros_prestados=[]

"""el append suma los libros prestados
   muestra a kien los presto
   sino muestra no disp"""

 def prestar_libro(self,libro):
  if  libro.disponible:
     self.libros_prestados.append(Libro)
     Libro.actualizar_disp(False)
     print(f"libro{libro.titulo} prestado a {self.nombre}")
  else:
     print("no disp")

"""se fija si esta el libro remove para quitar devolver libro"""
 def devolver_libro(self, libro):
     if libro in self.libro_prestados:
     self.libros_prestados.remove(libro)
     libro.actualizar_disp(True)
     print(f"libro{libro.titulo} devuelto por {self.nombre}")

"""libros q tiene la biblio lista bibliotecarios"""

class Bibliotecario:
 def __init__(self, id_bibliotecario, nombre):
 self.id_bibliotecario= id_bibliotecario
 self.nombre= nombre

 def añadir_libro(self, biblioteca,libro):
 biblioteca.libro.append(libro)
 print(f"{libro.titulo} añadido")

 def eliminar_libro(self, biblioteca, libro):
  if libro inbiblioteca.libros:
  biblioteca.libros.remove(libro)
  print(f"Libro{libro.titulo} eliminado")

"""atributos:libros usuarios y bibliotecarios

metodos: registro de usuarios listas
       eliminar users del sistema
       muestra libros disp o no
       lista de usurios registrados
       list [] para agregarlos en lista"""


class Biblioteca:
def __init__(self):
self.libros=[]
self.usuarios=[]
self.bibliotecarios=[]

def resg_usuario(self, usuario):
self.usuarios.append(usuario)
print(f"usuasrio{usuario.nombre} registrado")

def elimiar_usuario(self, usuario):
if usuario in self.usuarios:
self.usuarios.remove(usuario)
print(f"usuario{usuario.nombre}eliminado del sist")

def listar_libros(self):
for libro in self.libros:
print(libro.mostrar_info())

def listar_usuarios(self):
for usuario in self.usuarios:
    print(f"{usuario.nombre}, email {usuario.email}")

"""id prestamo ident cada prestamo
 libro prestado a q usuario
 fecvha de prestamo y fecha devolucion

 metodos. finalizar prestamo

 recuerda al usuario cuando debe finalizar el prestamo"""

class Prestamo:
  def __init__(self, id_prestamo, libro, usuario, fecha_prestamo, fecha_dev):
      self.id_prestamo= id_prestamo
      self libro=libro
      self usuario=usuario
      self fecha_prestamo=fecha_prestamo
      self fecha_dev=fecha_dev

  def finalizar_prestamo(self):
      print(f"prestamo de {self.libro.titulo}finalizado.
            debe ser devuelto por{self.usuario.nombre}
            antes de {self.fecha_devolucion}")


"""codigo de ejemplo en youtube codigo espinoza-automatiza tu vida
POO en phyton: crea un sistema de bibliotecas hasta min 8"""




