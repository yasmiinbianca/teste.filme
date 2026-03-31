from models.filme_models import Filme
from db import db                        
import json                              
from flask import make_response          

def create_filme(filme_data):           
    novo_filme = Filme(                  
        titulo=filme_data['titulo'],     
        genero=filme_data['genero'], 
        duracao=filme_data['duracao'],   
        lancamento=filme_data['lancamento'],  
        diretor=filme_data['diretor']
        
    )
    db.session.add(novo_filme)          
    db.session.commit()                  
    response = make_response(            
        json.dumps({                    
            'mensagem': 'Filme cadastrado com sucesso.',  
            'filme': novo_filme.json()   
        }, sort_keys=False)              
    )
    response.headers['content-Type'] = 'application/json'  
    return response                      

