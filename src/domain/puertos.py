from typing import Protocol


class RepositorioProducto(Protocol):

  def leer_productos(self):
    ...

  def crear_producto(self, producto: str, marca: str, precio: float):
    ...

  def actualizar_producto(self, idproducto: int, producto: str, marca: str, precio: float):
    ...

  def eliminar_producto(self, idproducto: int):
    ...


class RepositorioImagenProducto(Protocol):

  def leer_imagenes(self):
    ...

  def crear_imagen(self, producto: str, descripcion: str, url: str):
    ...

  def actualizar_imagen(self, producto: str, descripcion: str, url: str):
    ...

  def eliminar_imagen(self, producto: str):
    ...

  def obtener_imagen(self, producto: str):
    ...
