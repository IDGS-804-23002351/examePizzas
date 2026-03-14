from flask import Flask, render_template, request,redirect,url_for
from flask import flash
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
from flask_migrate import Migrate
from flask import g
from models import db
import forms
from pizzas.routes import pizzas
from consultas import consultas_bp
app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

app.secret_key='clave_secreta'
csrf = CSRFProtect(app) 
db.init_app(app)
migrate = Migrate(app,db)
app.register_blueprint(pizzas)
app.register_blueprint(consultas_bp)
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.route("/", methods=['GET', 'POST'])
def index():
    return render_template("index.html")
if __name__ == '__main__':
    app.run(debug=True)