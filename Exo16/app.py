# Exercice 16 : mini-application CRUD (voir TP slides 48-49)
# Import des fonctions de Flask (voir cours slide 97)
from flask import Flask, render_template, request, redirect
# Step_1 : importer le connecteur MySQL (voir cours slide 98)
from flaskext.mysql import MySQL

# Création du serveur Web (voir cours slide 97)
app = Flask(__name__)
# Step_2 : créer l'objet MySQL (voir cours slide 99)
mysql = MySQL()

# Step_4 : paramètres du serveur de base de données (voir cours slides 101-102)
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Step_3 : lier MySQL à l'application (voir cours slide 100)
mysql.init_app(app)


# Fonction qui lit toutes les personnes (voir cours slide 103)
def lire_personnes():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person ORDER BY id")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data


# Fonction qui exécute une requête de modification (voir cours slide 108)
def executer(requete, valeurs):
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute(requete, valeurs)
    # Valider la requête (voir cours slide 108)
    conn.commit()
    cursor.close()
    conn.close()


# Accueil : tableau et total des points (voir TP slides 44 et 48)
@app.route('/')
def index():
    data = lire_personnes()
    total = sum(d[3] or 0 for d in data)
    return render_template('index.html', data=data, total=total)


# Pages des trois formulaires (voir TP slides 32, 36, 40)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Insertion (voir TP slide 33 et cours slide 108)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]
    # Plus grand id actuel, ou 0 si la table est vide (voir TP slide 33)
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    cursor.close()
    conn.close()
    new_ID = (max_ID or 0) + 1
    executer("INSERT INTO person VALUES (%s, %s, %s, %s)",
             (new_ID, nom, prenom, points))
    # Retour à l'accueil (voir TP slide 49)
    return redirect('/')


# Mise à jour (voir TP slide 37)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]
    executer("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
             (nom, prenom, points, id))
    return redirect('/')


# Suppression (voir TP slide 41)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form["valId"]
    executer("DELETE FROM person WHERE id=%s", (id,))
    return redirect('/')


# Données au format JSON (voir TP slide 49)
@app.route('/dataJson')
def dataJson():
    # Transformer chaque ligne en dictionnaire
    data = [{"id": d[0], "nom": d[1], "prenom": d[2], "points": d[3]}
            for d in lire_personnes()]
    return render_template('dataJson.html', data=data)


# Lancer le serveur sur le port 5000 (voir TP slide 32 et cours slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)
