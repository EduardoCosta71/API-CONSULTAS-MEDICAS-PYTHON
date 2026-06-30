from flask import Flask
from rotas import rotas

app = Flask(__name__)

app.register_blueprint(rotas)

if __name__ == "__main__":
    app.run(port=5000, host='localhost', debug=True)


