
import asyncio # importa sincronización input output
import tornado # importa framework
import sqlite3 # importa sqlite para BD
from categorias import * #se importa desde módulo categorias
from productos import * #se importa desde módulo productos
from menu import *
from comandas import * #importamos desde comandas.py
from cocina import * #importamos desde cocina.py
con = sqlite3.connect("comandas.db") #conección a sqlite

##################################################

class MainHandler(tornado.web.RequestHandler):
  def get(self):
    self.render("plantillas/principal.html",encabezado="primer nivel")
      
###################################################

def crear_tablas() :
  cur = con.cursor()
  archivo = open("tablas.sql")
  script = archivo.read()
  archivo.close()
  cur.executescript(script)

####################################################

def make_app():
    return tornado.web.Application([
        (r"/"                           , MainHandler),
        (r"/categorias"                 , CategoriasIndex),
        (r"/categorias/agregar"         , CategoriasAgregar),
        (r"/categorias/borrar/([0-9]+)" , CategoriasBorrar),
        (r"/categorias/editar/([0-9]+)" , CategoriasEditar),
        (r"/productos"                  , ProductosIndex),
        (r"/productos/agregar"          , ProductosAgregar),
        (r"/productos/borrar/([0-9]+)"  , ProductosBorrar),
        (r"/productos/editar/([0-9]+)"  , ProductosEditar),
        (r"/menu"                       , MenuIndex),
        (r"/comandas"                   , ComandasIndex),                 
        (r"/comandas/agregar"           , ComandasAgregar),
        (r"/comandas/productos/([0-9]+)"  , ComandasProductos),
        (r"/cocina"                     , CocinaIndex),
        (r"/cocina/([0-9]+)"            , CocinaPendiente)     
    ],debug=True)

####################################################

async def main():
    app = make_app()
    app.listen(8888)
    await asyncio.Event().wait()

####################################################

if __name__ == "__main__":
  crear_tablas()
  asyncio.run(main())