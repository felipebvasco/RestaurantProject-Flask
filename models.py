from app import db

class Usuarios(db.Model):
    nickname = db.Column(db.String(10), primary_key=True) 
    nome = db.Column(db.String(30), nullable=False)
    senha = db.Column(db.String(100), nullable=False)

    def __repr__(self):
        return '<Name %r>' % self.name

class Bebidas(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    base = db.Column(db.String(20), nullable=False)
    tamanho = db.Column(db.Integer, nullable=False)
    alcool = db.Column(db.Integer, nullable=False)
    preco = db.Column(db.Float(3.2), nullable=False)

    def __repr__(self):
        return '<Name %r>' % self.name

class Pratos(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), nullable=False)
    proteina = db.Column(db.String(15), nullable=False)
    peso = db.Column(db.Integer, nullable=False)
    origem = db.Column(db.String(20), nullable=False)
    preco = db.Column(db.Float(3.2), nullable=False)
    
    def __repr__(self):
        return '<Name %r>' % self.name
