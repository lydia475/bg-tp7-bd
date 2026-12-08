# Exercice 12 : insertion avec Flask et MySQL (voir TP slides 32-34)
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


# Route qui affiche le formulaire (voir TP slide 32)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Route qui reçoit les données du formulaire (voir cours slide 108)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire (voir cours slide 108)
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Se connecter à la base de données (voir cours slide 108)
    conn = mysql.connect()
    # On crée un curseur (voir cours slide 108)
    cursor = conn.cursor()

    # Récupérer le plus grand id de la table person (voir TP slide 33)
    cursor.execute("SELECT max(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    # Le nouvel id est le dernier id + 1 (voir TP slide 33)
    new_ID = max_ID + 1

    # Insertion (les %s protègent contre les injections SQL) (voir cours slide 108)
    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)",
                   (new_ID, nom, prenom, points))
    # On confirme la requête (voir cours slide 108)
    conn.commit()
    # On ferme le curseur et la connexion (voir cours slide 108)
    cursor.close()
    conn.close()

    # Retour au formulaire (voir TP slide 33 et cours slide 109)
    return redirect('formAdd')

# Route qui affiche le formulaire de mise à jour (voir TP slide 36)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Route qui modifie une personne (voir TP slide 37)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # Récupération des données du formulaire (voir TP slide 37)
    id = request.form["valId"]
    nom = request.form["valNom"]
    prenom = request.form["valPrenom"]
    points = request.form["valPoints"]

    # Connexion et curseur (voir TP slide 37 et cours slide 108)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Mise à jour de la ligne qui a cet id (voir TP slide 37)
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s",
                   (nom, prenom, points, id))

    # Valider puis fermer (voir TP slide 37)
    conn.commit()
    cursor.close()
    conn.close()

    # Retour au formulaire (voir TP slide 37)
    return redirect('/formUpdate')

# Route qui affiche le formulaire de suppression (voir TP slide 40)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Route qui supprime une personne (voir TP slide 41)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # Récupération de l'id (voir TP slide 41)
    id = request.form["valId"]

    # Connexion et curseur (voir TP slide 41 et cours slide 108)
    conn = mysql.connect()
    cursor = conn.cursor()

    # Suppression de la ligne qui a cet id (voir TP slide 41)
    cursor.execute("DELETE FROM person WHERE id=%s", (id,))

    # Valider puis fermer (voir TP slide 41)
    conn.commit()
    cursor.close()
    conn.close()

    # Retour au formulaire (voir TP slide 41)
    return redirect('/formDelete')

# Route d'accueil : afficher les personnes (voir TP slide 44 et cours slide 103)
@app.route('/')
def index():
    # Connexion et curseur (voir cours slide 103)
    conn = mysql.connect()
    cursor = conn.cursor()
    # Sélection de toutes les personnes (voir TP slide 44)
    cursor.execute("SELECT * FROM person")
    # Récupérer toutes les lignes (voir cours slide 103)
    data = cursor.fetchall()
    # Fermer le curseur et la connexion (voir TP slide 44)
    cursor.close()
    conn.close()
    # Envoyer les données à la page (voir TP slide 44)
    return render_template('index.html', data=data)
# Lancer le serveur sur le port 5000 (voir TP slide 32 et cours slide 97)
if __name__ == '__main__':
    app.run(port=5000, debug=True)