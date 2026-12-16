# Importation des outils Flask ( slide 97)
from flask import Flask, request, redirect, render_template

# Step1
# Importation du connecteur Flask-MySQL ( slide 98)
from flaskext.mysql import MySQL

# Creation du serveur web Flask ( slide 97)
app = Flask(__name__)

# Step2
# Instance du connecteur MySQL ( slide 99)
mysql = MySQL()

# Step4
# Configuration ( slides 101-102)
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
app.config['MYSQL_DATABASE_HOST'] = 'localhost'

# Step_3
# Initialisation du connecteur avec l'application ( slide 100)
mysql.init_app(app)


# Affiche le formulaire d'ajout 
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Affiche le formulaire de mise a jour 
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Affiche le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Insertion d'une personne, methode POST ( slides 108-110)
@app.route('/addPerson', methods=['POST'])
def doAddPerson():

 # Recuperation des donnees du formulaire ( slide 108)
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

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
    return redirect('/formAdd')


# Mise a jour d'une personne avec la methode POST
@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():

 # Recuperation des donnees du formulaire ( slide 108)
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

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
    return redirect('/formUpdate')


# Suppression d'une personne, methode POST 
@app.route('/deletePerson', methods=['POST'])
def deletePerson():

 # Recuperation des donnees du formulaire ( slide 108)
    id = request.form['valId']

 # Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

 # Execution de la requete SQL ( slide 103)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

 # Validation de la modification dans la base ( slide 108)
    conn.commit()

 # Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

 # Redirection vers une autre route ( slide 108)
    return redirect('/formDelete')


# Route d'accueil : lecture et affichage des personnes ( slides 103-105)
@app.route('/')
def index():

# Connexion a la base et creation du curseur ( slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()

# Execution de la requete SQL ( slide 103)
    cursor.execute("SELECT * FROM person")

 # Recuperation de toutes les lignes ( slide 103)
    data = cursor.fetchall()

 # Fermeture du curseur et de la connexion ( slide 103)
    cursor.close()
    conn.close()

# Envoi des donnees au template (slide 103)
    return render_template('index.html', data=data)
# Lancement du serveur sur le port 5000 (cours slide 97 et TP7:slide 32)
if __name__ == '__main__':
    app.run(port=5000, debug=True)