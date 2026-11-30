from flask import Flask # importamos la clase Flask 
from flask import render_template

app = Flask(__name__) # creamos la instancia u objeto de la clase Flask

# creamos las rutas a nuestros ficheros
@app.route('/home')
@app.route('/')

# creamos una función que llame a los contenidos de mi aplicación
def home():
    # return 'Hola, mundo'
    # return '<html><head></head><body><h1>Holi holi</h1></body></html>'
    return render_template('index.html')

# llamamos a la función
if __name__ == '__main__':
    app.run(debug=True)