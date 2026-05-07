from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///biblioteca.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Creacion de nuestra tabla intermedia
libro_genero = db.Table(
    "libro_genero",
    db.Column("libro_id",db.Integer,db.ForeignKey("libro.id"), primary_key = True),
    db.Column("genero_id",db.Integer,db.ForeignKey("genero.id"), primary_key = True)
    )   

# Definicion de modelos 
# Tabla Libro
class Libro(db.Model):
    __tablename__ = 'libro'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable = False)
    anio = db.Column(db.Integer, nullable = False)
    # llave foranea
    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'), nullable=False)
    
    # Relacion N - M con la tabla Generos
    generos = db.relationship("Genero", secondary=libro_genero,backref="libros")
    
    def __repr__(self):
        return f"<Libro: titulo={self.titulo}>"

# Tabla Autor
class Autor(db.Model):
    __tablename__ = "autor"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable = False)
    nacionalidad = db.Column(db.String(100), nullable = False)
    
    # Relacion 1 - N con la tabla Libro
    libros = db.relationship("Libro",backref="autor",cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Autor: nombre={self.nombre}>"
    
# Tabla Genero
class Genero(db.Model):
    __tablename__ = "genero"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable = False)
    
    def __repr__(self):
        return f"<Genero: nombre={self.nombre}>"
    
# Inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print(" Base de datos creada satisfactoriamente ")
    
# Insertar Registros
def insertar_datos():
    with app.app_context():
        # Crear Autores
        a1 = Autor(nombre = "Gabriel Garcia Marquez", nacionalidad= "Colombiano")
        a2 = Autor(nombre = "Suzanne Collins", nacionalidad= "Estadounidense")
        a3 = Autor(nombre = "J.K. Rowling", nacionalidad= "Británica")
        
        # Crear Libros
        l1 = Libro(titulo = "Cien años de soledad", anio = "1950", autor=a1)
        l2 = Libro(titulo = "El viento en los sauces", anio = "1908", autor=a2)
        l3 = Libro(titulo = "Harry Potter", anio = "1997", autor=a3)
        l4 = Libro(titulo = "Los juegos del hambre", anio = "2008", autor=a2)
        l5 = Libro(titulo = "Ciencia y tecnologia futurista", anio = "2010", autor=a1)
        
        # Crear Generos
        g1 = Genero(nombre="Ciencia Ficción")
        g2 = Genero(nombre="Novela")
        g3 = Genero(nombre="Fantasia")
        g4 = Genero(nombre="Técnologia")
        
        l1.generos.append(g2)
        l2.generos.extend([g2,g3])
        l3.generos.append(g3)
        l4.generos.extend([g1,g2])
        l5.generos.append(g4)
            
        db.session.add_all([a1,a2,a3,l1,l2,l3,l4,l5,g1,g2,g3,g4])
        db.session.commit()
        print("Libros, Autores y Generos Insertados Correctamente")
        
        
def consultar_datos():
    with app.app_context():

        print("\nAutores y sus libros:")
        autores = Autor.query.all()
        for autor in autores:
            print(f"{autor.nombre}:")
            for libro in autor.libros:
                print(f"\n  - {libro.titulo}")

        print("\nGéneros y sus libros:")
        generos = Genero.query.all()
        for genero in generos:
            print(f"{genero.nombre}:")
            for libro in genero.libros:
                print(f"\n  - {libro.titulo}")
                
                
def actualizar_datos():
    with app.app_context():

        libro = Libro.query.filter_by(id=1).first()
        if libro:
            libro.titulo = "Las mil y una noche (Actualizado)"
            db.session.commit()
            print("\nLibro actualizado")


def eliminar_datos():
    with app.app_context():

        autor = Autor.query.filter_by(id=1).first()
        if autor:
            db.session.delete(autor)
            db.session.commit()
            print("Autor eliminado (y sus libros en cascada)")



if __name__ == "__main__":
    #init_db()
    #insertar_datos()
    #actualizar_datos()
    eliminar_datos()
    consultar_datos()
    
    