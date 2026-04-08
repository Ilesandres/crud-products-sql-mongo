from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


# Casos de uso para Productos (MySQL)
def listar_productos(repositorio: RepositorioProducto):
  return repositorio.leer_productos()


def crear_producto(repositorio: RepositorioProducto, producto: str, marca: str, precio: float):
  return repositorio.crear_producto(producto, marca, precio)


def actualizar_producto(repositorio: RepositorioProducto, idproducto: int, producto: str, marca: str, precio: float):
  return repositorio.actualizar_producto(idproducto, producto, marca, precio)


def eliminar_producto(repositorio: RepositorioProducto, idproducto: int):
  return repositorio.eliminar_producto(idproducto)


# Casos de uso para Imágenes (MongoDB)
def listar_imagenes(repositorio: RepositorioImagenProducto):
  return repositorio.leer_imagenes()


def crear_imagen(repositorio: RepositorioImagenProducto, producto: str, descripcion: str, url: str):
  return repositorio.crear_imagen(producto, descripcion, url)


def actualizar_imagen(repositorio: RepositorioImagenProducto, producto: str, descripcion: str, url: str):
  return repositorio.actualizar_imagen(producto, descripcion, url)


def eliminar_imagen(repositorio: RepositorioImagenProducto, producto: str):
  return repositorio.eliminar_imagen(producto)


def obtener_imagen(repositorio: RepositorioImagenProducto, producto: str):
  return repositorio.obtener_imagen(producto)
