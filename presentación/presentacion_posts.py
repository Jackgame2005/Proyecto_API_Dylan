from prettytable import PrettyTable, HRuleStyle

from negocio import get_posts,post_posts

def obtener_users():
    '''
    Método para obtener users desde negocio y mostrarlos con librería PrettyTable.
    '''
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_posts(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)

def crear_user():
    '''
    Método para solictar data de user y crear user enviándolo desde negocio.
    '''
    id_usuario = input('Ingrese ID de usuario [1-10]: ')
    titulo = input('Título de la Publicación: ')
    contenido = input('Contenido de la Publicación: ')
    
    post_posts(id_usuario,titulo,contenido)