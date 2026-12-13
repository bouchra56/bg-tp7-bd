from flask import Flask, request, redirect, render_template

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

#initialisation du connecteur avec la configuration flask (vu dans le slide 100)
mysql.init_app(app)

@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

@app.route('/addPerson', methods=['POST'])
def addPerson():

    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    #ouverture du connexion vers la base db_persons (vu dans les slides 99-102)
    conn = mysql.connect()

    # Creation du curseur(vu dans les slides 106-110
    cursor = conn.cursor()   
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0] or 0
    new_ID = max_ID + 1

    #on execute une requete SQL(slide 103)
    cursor.execute(
        "INSERT INTO person VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )
    # commit()  (vu dans les slides 106-110)
    conn.commit()   


    #on ferme la connexion (slide 103)
    cursor.close()  
    conn.close()
    return redirect('/formAdd')


@app.route('/updatePerson', methods=['POST'])
def doUpdatePerson():

    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    #ouverture du connexion vers la base db_persons (vu dans les slides 99-102)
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

    return redirect('/formUpdate')


@app.route('/deletePerson', methods=['POST'])
def deletePerson():

    id = request.form['valId']

     #ouverture du connexion vers la base db_persons (vu dans les slides 99-102)
    conn = mysql.connect()

    # Creation du curseur(vu dans les slides 106-110
    cursor = conn.cursor()

    #on execute une requete SQL(slide 103)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    # commit()  (vu dans les slides 106-110)
    conn.commit()

    #on ferme la connexion (slide 103)
    cursor.close()
    conn.close()

    return redirect('/formDelete')

@app.route('/')
def index():

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM person")

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(port=5000, debug=True)