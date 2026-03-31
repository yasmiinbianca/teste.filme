from db import db                       

class Filme(db.Model):                 
    __tablename__ = 'filmes'              
        
    titulo = db.Column(db.String(80), nullable=False)     
    genero = db.Column(db.String(80), nullable=False)     
    duracao = db.Column(db.Integer, nullable=False)       
    lancamento = db.Column(db.Integer, nullable=False)   
    diretor = db.Column(db.String(80), nullable=False)

    def json(self):                                        
        return {           
            'titulo': self.titulo,    
            'genero': self.genero,      
            'duracao': self.duracao,
            'lancamento': self.lancamento,
            'diretor': self.diretor           
        }
