import tornado, sqlite3
con = sqlite3.connect("comandas.db")

######################################################

class ProductosIndex(tornado.web.RequestHandler):
    def get(self):
      cur = con.cursor()
      cur.execute("Select * from productos")
      datos = cur.fetchall()
     
      self.render("plantillas/productos_index.html", productos = datos)

######################################################

class ProductosAgregar(tornado.web.RequestHandler):
    
    def get(self):
      cur = con.cursor()
      cur.execute("select id, nombre from categorias order by nombre")
      categorias = cur.fetchall()
      self.render("plantillas/productos_agregar.html", categorias=categorias)
      #por Lu
    
    def post(self):
      cur = con.cursor()
      nombre = self.get_body_argument("nombre")
      precio = self.get_body_argument("precio")
      categoria_id = self.get_body_argument("categorias_id")

      q = "insert into productos(nombre, precio, categorias_id) values('{}','{}','{}')"  
        
      cur.execute(q.format(nombre, precio, categoria_id))
      con.commit()
      self.redirect("/productos")

#######################################################
class ProductosBorrar(tornado.web.RequestHandler):
    
  def get(self, id):
    cur= con.cursor()
    q = "delete from productos where id='{}'".format(id)
    cur.execute(q)
    con.commit()
    self.redirect("/productos")
    

####################################
class ProductosEditar(tornado.web.RequestHandler):
  def get(self, id):
    cur = con.cursor()
    cur.execute("select * from productos where id = '{}'".format(id))
    datos = cur.fetchone()
    self.render("plantillas/productos_editar.html", produ = datos)
    

  def post(self,id):
    cur = con.cursor()
    nombre = self.get_body_argument('nombre')
    precio = self.get_body_argument('precio') 
    cat_id = self.get_body_argument('categorias_id')
    q = "update productos set nombre='{}',precio='{}', categorias_id='{}' where id='{}'"
    cur.execute(q.format(nombre, precio, cat_id,id))
    con.commit()
    self.redirect("/productos")
    