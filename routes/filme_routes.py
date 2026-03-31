from flask import Blueprint, request                  
                                                      
                                                      

from controllers.filme_controllers import create_filme 
                                                    

filme_routes = Blueprint('filme_routes', __name__)   
                                                    

@filme_routes.route('/Filme', methods=['POST'])       
def carros_post():                            
    return create_filme(request.json)                 
