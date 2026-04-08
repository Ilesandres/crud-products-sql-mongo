from src.config.mongo_connection import get_mongo_connection
from src.config.mysql_connection import get_mysql_connection


class ProductoMysql:

  @staticmethod
  def leer_productos():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto AS p")
      datos = cursor.fetchall()
      connection.close()

    return datos

  @staticmethod
  def crear_producto(producto: str, marca: str, precio: float):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute(
          "INSERT INTO producto (producto, marca, precio) VALUES (%s, %s, %s)",
          (producto, marca, precio)
        )
        connection.commit()
        return True
    except Exception as e:
      print(f"Error al crear producto: {e}")
      return False
    finally:
      connection.close()

  @staticmethod
  def actualizar_producto(idproducto: int, producto: str, marca: str, precio: float):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute(
          "UPDATE producto SET producto=%s, marca=%s, precio=%s WHERE idproducto=%s",
          (producto, marca, precio, idproducto)
        )
        connection.commit()
        return cursor.rowcount > 0
    except Exception as e:
      print(f"Error al actualizar producto: {e}")
      return False
    finally:
      connection.close()

  @staticmethod
  def eliminar_producto(idproducto: int):
    connection = get_mysql_connection()
    try:
      with connection.cursor() as cursor:
        cursor.execute("DELETE FROM producto WHERE idproducto=%s", (idproducto,))
        connection.commit()
        return cursor.rowcount > 0
    except Exception as e:
      print(f"Error al eliminar producto: {e}")
      return False
    finally:
      connection.close()


class ImagenProductoMongo:

  @staticmethod
  def leer_imagenes():
    db = get_mongo_connection()
    
    imagenes = []
    try:
      # La colección usada en este proyecto es 'producto' (ver dbs/mercancia.js)
      archivos = list(
        db.producto.find(
          {},
          {
            "_id": 1,
            "producto": 1,
            "descripcion": 1,
            "url": 1,
          },
        )
      )
      for archivo in archivos:
        file_data = {
          "producto": archivo.get("producto", ""),
          "descripcion": archivo.get("descripcion", ""),
          "url": archivo.get("url", ""),
          "_id": str(archivo.get("_id", ""))
        }
        imagenes.append(file_data)
      print(f"[DEBUG] Imágenes encontradas: {len(imagenes)}")
      for img in imagenes:
        print(f"[DEBUG] Imagen: {img}")
    except Exception as e:
      print(f"Error al leer imágenes: {e}")
      import traceback
      traceback.print_exc()
    
    return imagenes

  @staticmethod
  def crear_imagen(producto: str, descripcion: str, url: str):
    try:
      db = get_mongo_connection()

      # Eliminar imagen anterior si existe
      db.producto.delete_one({"producto": producto})

      # Crear nuevo documento con estructura URL
      documento = {
        "producto": producto,
        "descripcion": descripcion,
        "url": url,
      }

      resultado = db.producto.insert_one(documento)
      print(f"[DEBUG] Imagen creada: {producto} con ID {resultado.inserted_id}")
      return resultado.inserted_id is not None
    except Exception as e:
      print(f"Error al crear imagen: {e}")
      import traceback
      traceback.print_exc()
      return False

  @staticmethod
  def actualizar_imagen(producto: str, descripcion: str, url: str):
    try:
      db = get_mongo_connection()

      # Actualizar documento existente
      resultado = db.producto.update_one(
        {"producto": producto},
        {
          "$set": {
            "producto": producto,
            "descripcion": descripcion,
            "url": url,
          }
        },
        upsert=True,
      )
      print(f"[DEBUG] Imagen actualizada: {producto}")
      return resultado.modified_count > 0 or resultado.matched_count > 0
    except Exception as e:
      print(f"Error al actualizar imagen: {e}")
      import traceback
      traceback.print_exc()
      return False

  @staticmethod
  def eliminar_imagen(producto: str):
    try:
      db = get_mongo_connection()

      resultado = db.producto.delete_one({"producto": producto})
      print(f"[DEBUG] Imagen eliminada: {producto}")
      return resultado.deleted_count > 0
    except Exception as e:
      print(f"Error al eliminar imagen: {e}")
      return False

  @staticmethod
  def obtener_imagen(producto: str):
    try:
      db = get_mongo_connection()

      archivo = db.producto.find_one({"producto": producto})
      if archivo and "url" in archivo:
        return archivo["url"]
      return None
    except Exception as e:
      print(f"Error al obtener imagen: {e}")
      return None
