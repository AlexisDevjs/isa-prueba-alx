from flask import Flask, render_template
 
app = Flask(_name_)
 
@app.route('/')
def index():
  titulo = "Alexis Castillo en Prueba de ISA con Flask"
  return render_template('index.html', titulo=titulo)
 
if _name_ == '_main_':
  app.run(host='0.0.0.0', debug=True, port=5000)