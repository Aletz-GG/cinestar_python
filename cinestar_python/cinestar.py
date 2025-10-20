from flask import Flask, render_template, url_for
import mysql.connector

app = Flask(__name__)
config = {"user" : "root", "database" : "cinestar"}
cnx = mysql.connector.connect(**config)
cursor = cnx.cursor(dictionary = True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/cines")
@app.route("/cines/<string:id>")
def cines(id=None):
    cursor.callproc("sp_getCines")
    for row in cursor.stored_results :
        cines = row.fetchall()

    return render_template("cines.html", cines = cines)

@app.route("/peliculas/<string:id>")
def peliculas(id=None):
    if id == None : return render_template("index.html")

    if id == "cartelera" or id == "estrenos" :
        id = 1 if id == "cartelera" else 2
        cursor.callproc("sp_getPeliculas", [id])
        for row in cursor.stored_results :
            peliculas = row.fetchall()
            
        if len(peliculas) == 0 : return render_template("index.html")
        return render_template("peliculas.html", peliculas = peliculas)
    
    if id.isnumeric():
        cursor.callproc("sp_getPelicula", [id])
        for row in cursor.stored_results :
            pelicula = row.fetchone()
            
        return render_template("pelicula.html", pelicula = pelicula)

    return render_template("index.html")

if __name__ == "__main__" :
    app.run(debug=True)