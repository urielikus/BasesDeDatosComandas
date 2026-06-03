import tornado, sqlite3
con = sqlite3.connect("comandas.db")

######################################################

class CategoriasIndex(tornado.web.RequestHandler):
    def get(self):
      cur = con.cursor()
      cur.execute("Select * from categorias")
      datos = cur.fetchall()
     
      self.render("plantillas/categorias_index.html", categorias = datos)

######################################################

class CategoriasAgregar(tornado.web.RequestHandler):
    def get(self):
      # Por Sergio Tafoya
      self.render("plantillas/categorias_agregar.html")
    
      #por Lu
    def post(self):
      cur = con.cursor()
      nombre = self.get_body_argument("nombre")
      q = "insert into categorias(nombre) values('{}');"
      q = q.format(nombre)
      cur.execute(q)
      con.commit()
      self.redirect("/categorias")

######################################################
class CategoriasBorrar(tornado.web.RequestHandler):
  def get(self, id):
    cur= con.cursor()
    q = "delete from categorias where id='{}'".format(id)
    cur.execute(q)
    con.commit()
    self.redirect("/categorias")
    

####################################
class CategoriasEditar(tornado.web.RequestHandler):
  def get(self, id):
    cur = con.cursor()
    cur.execute("select * from categorias where id = '{}'".format(id))
    datos = cur.fetchone()
    self.render("plantillas/categorias_editar.html", catego = datos)
    
  def post(self,id):
    cur = con.cursor()
    nombre = self.get_body_argument('nombre')
    q = "update categorias set nombre = '{}' where id = '{}'".format(nombre, id)
    cur.execute(q)
    con.commit()
    self.redirect("/categorias")

  