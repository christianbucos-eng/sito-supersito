from flask import Flask, render_template

app = Flask(__name__)

menu_sito = [
    {"nome": "Ingredienti", "endpoint": "home"},
    {"nome": "Ricette", "endpoint": "ricerca"},
]

@app.route("/")
def home():
    return render_template("paginaprinc.html", menu=menu_sito)

@app.route("/ricerca")
def ricerca():
    return render_template("pagina_ricerca.html", menu=menu_sito)

if __name__ == "__main__":
    app.run(debug=True)