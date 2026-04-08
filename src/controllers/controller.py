from flask import Blueprint, render_template, request, redirect, url_for

from src.application.casos_uso import (
  listar_imagenes, listar_productos, crear_producto, actualizar_producto,
  eliminar_producto, crear_imagen, actualizar_imagen, eliminar_imagen, obtener_imagen
)
from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def crear_blueprint_productos(
  repositorio_producto: RepositorioProducto,
  repositorio_imagen: RepositorioImagenProducto,
):
  productos_c = Blueprint(
    'productos_c', __name__, template_folder='../templates'
  )

  # Rutas para Productos MySQL
  @productos_c.route("/productos")
  def obtener_productos():
    data = listar_productos(repositorio_producto)
    return render_template("productos.html", data=data)

  @productos_c.route("/productos/crear", methods=["POST"])
  def crear_prod():
    producto = request.form.get('producto')
    marca = request.form.get('marca')
    precio = request.form.get('precio')
    url = request.form.get('url', '')
    descripcion = request.form.get('descripcion', '')

    if producto and marca and precio:
      try:
        precio_float = float(precio)
        resultado = crear_producto(repositorio_producto, producto, marca, precio_float)
        if resultado:
          # Crear imagen correspondiente en MongoDB con URL
          crear_imagen(repositorio_imagen, producto, descripcion, url)
      except ValueError:
        pass
    
    return redirect(url_for('productos_c.obtener_productos'))

  @productos_c.route("/productos/actualizar/<int:idproducto>", methods=["POST"])
  def actualizar_prod(idproducto):
    producto_antiguo = request.form.get('producto_antiguo')
    producto = request.form.get('producto')
    marca = request.form.get('marca')
    precio = request.form.get('precio')
    url = request.form.get('url', '')
    descripcion = request.form.get('descripcion', '')
    
    if producto and marca and precio:
      try:
        precio_float = float(precio)
        resultado = actualizar_producto(repositorio_producto, idproducto, producto, marca, precio_float)
        if resultado:
          # Actualizar imagen correspondiente en MongoDB con URL
          if producto_antiguo and producto_antiguo != producto:
            eliminar_imagen(repositorio_imagen, producto_antiguo)
          actualizar_imagen(repositorio_imagen, producto, descripcion, url)
      except ValueError:
        pass
    
    return redirect(url_for('productos_c.obtener_productos'))

  @productos_c.route("/productos/eliminar/<int:idproducto>", methods=["POST"])
  def eliminar_prod(idproducto):
    # Obtener el nombre del producto antes de eliminarlo
    productos = listar_productos(repositorio_producto)
    producto_nombre = None
    for p in productos:
      if p['idproducto'] == idproducto:
        producto_nombre = p['producto']
        break
    
    resultado = eliminar_producto(repositorio_producto, idproducto)
    if resultado and producto_nombre:
      # Eliminar imagen correspondiente en MongoDB
      eliminar_imagen(repositorio_imagen, producto_nombre)
    
    return redirect(url_for('productos_c.obtener_productos'))

  # Rutas para Imágenes MongoDB
  @productos_c.route("/imagenes_productos")
  def obtener_imagenes():
    data2 = listar_imagenes(repositorio_imagen)
    return render_template("imagenes_productos.html", data2=data2)

  @productos_c.route("/imagenes_productos/crear", methods=["POST"])
  def crear_img():
    producto = request.form.get('producto')
    descripcion = request.form.get('descripcion')
    url = request.form.get('url')

    if producto and descripcion and url:
      crear_imagen(repositorio_imagen, producto, descripcion, url)
    
    return redirect(url_for('productos_c.obtener_imagenes'))

  @productos_c.route("/imagenes_productos/actualizar/<producto>", methods=["POST"])
  def actualizar_img(producto):
    descripcion = request.form.get('descripcion')
    url = request.form.get('url')

    if descripcion and url:
      actualizar_imagen(repositorio_imagen, producto, descripcion, url)
    
    return redirect(url_for('productos_c.obtener_imagenes'))

  @productos_c.route("/imagenes_productos/eliminar/<producto>", methods=["POST"])
  def eliminar_img(producto):
    eliminar_imagen(repositorio_imagen, producto)
    return redirect(url_for('productos_c.obtener_imagenes'))

  @productos_c.route("/imagen/<producto>")
  def obtener_img(producto):
    """Redirige a la URL de imagen almacenada en MongoDB"""
    url_imagen = obtener_imagen(repositorio_imagen, producto)
    if isinstance(url_imagen, str) and url_imagen:
      return redirect(url_imagen)
    return "", 404

  return productos_c






