import requests
from prettytable import PrettyTable

from auxiliares.urls import posts_url



def get_posts(tabla:PrettyTable):
    '''Método para obtener users desde API JSONPLACEHOLDER'''
    respuesta = requests.get(posts_url)
    tabla.field_names = ['Id','Id Usuario','Título','Contenido']
    tabla.max_width = {
        'Id':10,
        'Id Usuario':10,
        'Título':30,
        'Contenido':100
    }

    if respuesta.status_code == 200:
        for user in respuesta.json():
            tabla.add_row([user['id'], user['userId'], user['title'], user['body']])

    return tabla

def post_posts(userId, title, body):
    '''
    Método de creación de users en JSONPLACEHOLDER
    user: 'id', 'userId', 'title', 'body'
    '''
    user = {
        'user_Id':userId,
        'title':title,
        'body':body
    }
    respuesta = requests.post(posts_url,json=user)

    if respuesta.status_code == 200 or respuesta.status_code == 201:
        print('Usuario creado con éxito:')
        print(f'Info de User: {respuesta.json()}')
    else:
        print('Su solicitud no ha sido procesada...')

def update_post():
    pass

