# Importation des outils Flask ( slide 97)
from flask import Flask, render_template, request, redirect

# Module json pour l'affichage des donnees 
import json

# Step1
# Importation du connecteur Flask-MySQL ( slide 98)
from flaskext.mysql import MySQL

# Creation du serveur web Flask ( slide 97)
app = Flask(__name__)

# Step2
# Instance du connecteur MySQL ( slide 99)
mysql = MySQL()

# Step4
# Configuration  ( slides 101-102)
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'

# Step3
# Initialisation du connecteur avec l'application ( slide 100)
mysql.init_app(app)


# Calcule la somme des points de toutes les personnes
def calculerPoints(persons):
    total = 0
    for person in persons:
        total = total + person["points"]
    return total


# Route d'accueil( slides 103-105)
@app.route("/")
def index():

# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

# Execution de la requete SQL ( slide 103)
    cursor.execute("SELECT * FROM person")
# Recuperation de toutes les lignes ( slide 103)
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

# Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

# Envoi des donnees au template ( slide 103)
    return render_template(
        "index.html",
        persons=persons,
        lignes=lignes,
        points=points
    )
# Affiche le formulaire d'ajout 
@app.route("/formAdd")
def formAdd():
    return render_template("formAdd.html")
# Insertion d'une personne avec la methode POST (slides 108-110)
@app.route("/addPerson", methods=["POST"])
def doAddPerson():
# Recuperation des donnees du formulaire ( slide 108)
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = int(request.form["valPoints"])
# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    new_ID = max_ID + 1

# Execution de la requete SQL ( slide 103)
    cursor.execute(
        "INSERT INTO person VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

# Validation de la modification dans la base ( slide 108)
    conn.commit()

# Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

# Redirection vers une autre route ( slide 108)
    return redirect("/")
# Affiche le formulaire de mise a jour 
@app.route("/formUpdate")
def formUpdate():
    return render_template("formUpdate.html")
# Mise a jour d'une personne, methode POST
@app.route("/updatePerson", methods=["POST"])
def doUpdatePerson():
# Recuperation des donnees du formulaire ( slide 108)
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = int(request.form["valPoints"])
# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

# Execution de la requete SQL ( slide 103)
    cursor.execute(
        "UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
        (nom, prenom, points, id)
    )
# Validation de la modification dans la base ( slide 108)
    conn.commit()
# Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

# Redirection vers une autre route ( slide 108)
    return redirect("/")
# Affiche le formulaire de suppression
@app.route("/formDelete")
def formDelete():
    return render_template("formDelete.html")
# Suppression d'une personne, methode POST
@app.route("/deletePerson", methods=["POST"])
def deletePerson():
# Recuperation des donnees du formulaire ( slide 108)
    identifiant = int(request.form["valId"])

# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()
# Execution de la requete SQL ( slide 103)
    cursor.execute(
        "DELETE FROM person WHERE id=%s",
        (identifiant,)
    )
# Validation de la modification dans la base ( slide 108)
    conn.commit()

# Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

# Redirection vers une autre route ( slide 108)
    return redirect("/")
# Affiche les donnees au format JSON 
@app.route("/dataJson")
def dataJson():

# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

# Execution de la requete SQl(slide 103)
    cursor.execute("SELECT * FROM person")
# Recuperation de toutes les lignes ( slide 103)
    result = cursor.fetchall()

# Chaque ligne (tuple) est transformee en dictionnaire
    persons = []
    for row in result:
        persons.append({
            "id": row[0],
            "nom": row[1],
            "prenom": row[2],
            "points": row[3]
        })

# Regroupement des personnes, du nombre de lignes et du total
    donnees = {
        "data": persons,
        "lignes": len(persons),
        "points": calculerPoints(persons)
    }

# Conversion du dictionnaire en texte JSON
    contenu = json.dumps(donnees)
    print(contenu)

# Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

    return render_template("dataJson.html", contenu=contenu)
# Lancement du serveur sur le port 5000 (cours slide 97 et TP7:slide 32)
if __name__ == "__main__":
    app.run(port=5000, debug=True)
    