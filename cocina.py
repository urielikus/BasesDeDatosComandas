import tornado, sqlite3
con = sqlite3.connect("comandas.db")

######################################################

class CocinaIndex(tornado.web.RequestHandler):
    def get(self):
      cur = con.cursor()
      cur.execute("Select * from comandas where estatus = 'Pendiente'")
      datos = cur.fetchall()
      self.render("plantillas/cocina_index.html", comandas = datos)
     
    def post(self):
      cur = con.cursor()
      estatus = self.get_body_argument('estatus')
      q = "update comandas set estatus = '{}' where id = '{}'".format(estatus, id)
      cur.execute(q)
      con.commit()
      self.redirect("/cocina")
######################################################

class CocinaPendiente(tornado.web.RequestHandler):
  def get(self, id):
    cur = con.cursor()
    cur.execute("select * from comandas where id = '{}'".format(id))
    datos = cur.fetchone()
    self.render("plantillas/cocina_index.html", pendi = datos)
    
  def post(self,id):
    cur = con.cursor()
    estatus = self.get_body_argument('estatus')
    q = "update comandas set estatus = '{}' where id = '{}'".format(estatus, id)
    cur.execute(q)
    con.commit()
    self.redirect("/cocina")