import tornado , sqlite3
con = sqlite3.connect("comandas.db")

######################################################

class ComandasIndex(tornado.web.RequestHandler):
    def get(self):
      cur = con.cursor()
      cur.execute("Select * from comandas where estatus <> 'Ocultar'")
      datos = cur.fetchall()      
      self.render("plantillas/comandas.html", comandas = datos)

    def post(self):
        cur     = con.cursor()
        id      = self.get_body_argument("id")
        estatus = self.get_body_argument("estatus")
        q       = "update comandas set estatus = '{}' where id = '{}'".format(estatus, id)
        cur.execute(q)
        con.commit()
        self.redirect("/comandas")
        
#######################################################

class ComandasAgregar(tornado.web.RequestHandler):
    
    def get(self):
      self.render("plantillas/comandas_agregar.html")    
    
    def post(self):
      cur = con.cursor()
      fecha = self.get_body_argument("fecha")
      hora = self.get_body_argument("hora")
      estatus = self.get_body_argument("estatus")
      q = "insert into comandas(fecha, hora, estatus) values('{}','{}','{}')"
      q = q.format(fecha, hora, estatus)
      cur.execute(q)
      
      con.commit()
      self.redirect("/comandas")
########################################################
class ComandasProductos(tornado.web.RequestHandler):
  def get(self,id):
    cur = con.cursor()
    cur.execute("select id, fecha, hora, estatus from comandas order by fecha")
    comandas = cur.fetchall()
        
    cur.execute("""select productos.id, productos.nombre, productos.precio, productos.categorias_id from productos order by nombre""")
    productos = cur.fetchall()
    self.render("plantillas/comandas_productos.html", comandas = comandas, productos = productos)
     
  def post(self,id):
    cur = con.cursor()
    cantidad = self.get_body_argument('cantidad')
    
    producto_id = self.get_body_argument('producto_id')
    
    comanda_id = self.get_body_argument('comanda_id')

    q = "insert into ordenes (cantidad, producto_id, comanda_id) values ('{}','{}','{}')".format(cantidad, producto_id, comanda_id)
    cur.execute(q)
    con.commit()
    self.redirect("/comandas")

      

    
