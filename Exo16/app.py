from flask import Flask, render_template, request, redirect

# importe le module json (vu dans le slide 33)
import json

#connecteur flask-mySQL (Cours, slides 94 et 98)
from flaskext.mysql import MySQL

#creation de l’app web flask (vu dans le slide 97)
app = Flask(__name__)

# creation de l’objet connecteur mySQL(vu dans le slide 99)
mysql = MySQL()

# parametre de connexion mySQL (vu dans le slide 102)
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = ''
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'

#initialisation du connecteur avec la configuration flask (vu dans le slide 100).
mysql.init_app(app)


#fonction pour calculer le total des points (vu dans le slide 41)
def calculerPoints(persons):
    total = 0
    #ici en utilise la boucle for (vu dans le slide 38)
    for person in persons:
        total = total + person["points"]
    return total


@app.route("/")
def index():

    #ouverture du connexion vers la base  (vu dans les slides 99-102)
    conn = mysql.connect()  

    # Creation du curseur(vu dans les slides 106-110)
    cursor = conn.cursor()

    #on execute une requete SQL(slide 103)
    cursor.execute("SELECT * FROM person")
    result = cursor.fetchall()

    
    persons = []
    for row in result:
        persons.append({
            "id": row[0],
            "nom": row[1],
            "prenom": row[2],
            "points": row[3]
        })

    lignes = len(persons)
    points = calculerPoints(persons)


    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    #retourne le template avec ses variables (slides 113 et 126)
    return render_template(
        "index.html",
        persons=persons,
        lignes=lignes,
        points=points
    )


# Route qui affiche le formulaire d'ajout (slide 113)
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")


# Route qui reçoit les données en POST (slide 132)
@app.route("/addPerson", methods=["POST"])
def addPerson():

    nom = request.form["nom"]
    prenom = request.form["prenom"]
    points = int(request.form["points"])

    #ouverture du connexion vers la base  (vu dans les slides 99-102)
    conn = mysql.connect() 

    # Creation du curseur(vu dans les slides 106-110)
    cursor = conn.cursor()

    #on execute une requete SQL(slide 103)
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

    # On execute une requete SQL
    cursor.execute(
        "INSERT INTO person VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # commit()  (vu dans les slides 106-110)
    conn.commit()

    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    return redirect("/")



@app.route("/formUpdate")
def formUpdate():
    return render_template("formUpdate.html")


@app.route("/updatePerson", methods=["POST"])
def doUpdatePerson():

    id = request.form["id"]
    nom = request.form["nom"]
    prenom = request.form["prenom"]
    points = int(request.form["points"])

    #ouverture du connexion vers la base  (vu dans les slides 99-102)
    conn = mysql.connect()

    # Creation du curseur(vu dans les slides 106-110
    cursor = conn.cursor()


    #on execute une requete SQL(slide 103)
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )


    # commit()  (vu dans les slides 106-110)
    conn.commit()

    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    return redirect("/")


@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")



@app.route("/deletePerson", methods=["POST"])
def deletePerson():

    
    identifiant = int(request.form["id"])

    #ouverture du connexion vers la base  (vu dans les slides 99-102)
    conn = mysql.connect()

    # Creation du curseur(vu dans les slides 106-110)
    cursor = conn.cursor()

    #on execute une requete SQL(slide 103)
    cursor.execute(
        "DELETE FROM person WHERE id=%s",
        (identifiant,)
    )

    # commit()  (vu dans les slides 106-110)
    conn.commit()

    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    return redirect("/")


# Route qui affiche les données en JSON (slide 33)
@app.route("/dataJson")
def dataJson():

    #ouverture du connexion vers la base  (vu dans les slides 99-102)
    conn = mysql.connect()

    # Creation du curseur(vu dans les slides 106-110
    cursor = conn.cursor()

    #on execute une requete SQL(slide 103)
    cursor.execute("SELECT * FROM person")
    result = cursor.fetchall()

    persons = []
    for row in result:
        persons.append({
            "id": row[0],
            "nom": row[1],
            "prenom": row[2],
            "points": row[3]
        })

    donnees = {
        "data": persons,
        "lignes": len(persons),
        "points": calculerPoints(persons)
    }

    #conversion du dictionnaire en JSON (vu dans le slide 33)
    contenu = json.dumps(donnees)
    print(contenu)

    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    return render_template("dataJson.html", contenu=contenu)


if __name__ == "__main__":
    app.run(debug=True)
