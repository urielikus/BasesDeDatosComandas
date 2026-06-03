create table if not exists categorias(
  id integer primary key autoincrement, 
  nombre char(50)
  );

create table if not exists productos(
  id integer primary key autoincrement, 
  nombre char(50),
  precio integer,
  categorias_id integer
  );

create table if not exists comandas(
  id      integer primary key autoincrement,
  fecha   char(15),
  hora    char (15),
  estatus char(15)
  );

create table if not exists ordenes(
  id integer primary key autoincrement,
  cantidad integer,
  producto_id integer,
  comanda_id integer
  );
