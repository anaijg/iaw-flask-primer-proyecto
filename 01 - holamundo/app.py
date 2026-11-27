from flask import Flask # importamos la clase Flask 

app = Flask(__name__) # creamos la instancia u objeto de la clase Flask

# creamos las rutas a nuestros ficheros
@app.route('/home')

# creamos una función que llame a los contenidos de mi aplicación
def home():
    return 'Hola, mundo'

# llamamos a la función
if __name__ == '__main__':
    app.run(debug=True)