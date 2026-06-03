import tornado , sqlite3
con = sqlite3.connect("comandas.db")

######################################################

class MenuIndex(tornado.web.RequestHandler):
    def get(self):
      cur = con.cursor()
        
      cur.execute("select id, nombre from categorias order by nombre")
      categorias = cur.fetchall()
        
      cur.execute("""
      select 
        productos.nombre, productos.precio, productos.categorias_id 
        from productos 
        order by nombre
        """)
      productos = cur.fetchall()
        
      self.render("plantillas/menu.html", 
        categorias = categorias, 
        productos = productos
      )
  
    

#######################################################
  
      

      

    
