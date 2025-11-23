
from flask import Flask, render_template,request,url_for,redirect,session
import mysql.connector
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)   
app.secret_key = os.urandom(24) 

UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

def db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  
        database="auth"
    )
    
@app.route('/annonce')
def annonce():
    conn=db_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM annonce ORDER BY id DESC")
    ann = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('annonce.html',annonces=ann)

@app.route("/")
def home():
   return render_template("index.html")

@app.route('/admin')
def admin():
    conn=db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT COUNT(*) AS total_users FROM log")
    users = cur.fetchone()
    cur.execute("SELECT count(*) AS total_annonces FROM annonce")
    annonces = cur.fetchone()
    cur.close()
    conn.close()
    return render_template('admin.html', users=users['total_users']-1, annonces=annonces['total_annonces'])
@app.route('/annonce_admin')
def annonce_admin():
    conn=db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM annonce ORDER BY id DESC")
    ann = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('annonce_admin.html',annonces=ann)

@app.route('/user_admin')
def user_admin():
    conn=db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM log WHERE role != 'admin' ORDER BY id DESC")
    users = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('user_admin.html',users=users)

@app.route('/bloquer_user/<int:user_id>')
def bloquer_user(user_id):
    conn=db_connection()
    cur = conn.cursor()
    cur.execute('update log set role = "bloque" where id = %s', (user_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('user_admin'))

@app.route('/debloque_user/<int:user_id>')
def debloque_user(user_id):
    conn=db_connection()
    cur = conn.cursor()
    cur.execute('update log set role = "user" where id = %s', (user_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('user_admin'))

@app.route('/login', methods=['POST','GET'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        mdp = request.form.get('mdp')
        if email == 'admin@gmail.com' and mdp == 'admin123':    
            session['email'] = email
            session['user_id'] = 1
            session['username'] = "admin"   
            session['role'] = 'admin'
            return redirect(url_for('admin'))
            
            return redirect(url_for('admin'))

        conn = db_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM log WHERE email=%s AND password=%s", (email, mdp))
        user = cur.fetchone()
        cur.close()
        conn.close()
        
        if user  :
            if user['role']=='bloque':
                return "votre compte est bloque veuillez contacter l admin"
            session['nom']=user['nom']
            session['user_id']=user['id'] 
              
            return render_template('connecte.html')
        else:
            return "Email ou mot de passe incorrect"
    
    return render_template("index.html")   


@app.route('/refuseannonce/<int:annonce_id>>')
def refuseannonce(annonce_id):
    conn = db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE mes_annonces SET etat = %s WHERE id = %s', ('refuse', annonce_id))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('annonce_admin'))

@app.route('/acceptannonce/<int:annonce_id>>')
def acceptannonce(annonce_id):
    conn = db_connection()
    cur = conn.cursor(dictionary=True) 

    cur.execute('SELECT * FROM mes_annonces WHERE id = %s', (annonce_id,))
    annonce = cur.fetchone()
    cur.execute('''
        INSERT INTO annonce (titre, prix, description, image, user_id, username, etat)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (annonce['titre'], annonce['prix'], annonce['description'],
          annonce['image'], annonce['user_id'], annonce['username'], 0))
    cur.execute('UPDATE mes_annonces SET etat = %s WHERE id = %s', ('accept', annonce_id))
    conn.commit()

    cur.close()
    conn.close()

    return redirect(url_for('annonce_admin'))

@app.route('/register', methods=['POST','GET'])
def register():
 if request.method == 'POST':
    email = request.form.get('email')
    mdp = request.form.get('mdp')
    nom = request.form.get('nom')
    c_mdp = request.form.get('c_mdp')
    prenom = request.form.get('prenom')
    telephone = request.form.get('tel')
    role = 'user'

    if c_mdp == mdp:
        conn = db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM log WHERE email = %s", (email,))
        user = cursor.fetchone()

        if user:
            return "Email est déjà utilisé."
        else:
        
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO `log` (email, password, nom, prenom, telephone, role) VALUES (%s, %s, %s, %s, %s, %s)",
                (email, mdp, nom, prenom, telephone, role)
            )
            user_id = cursor.lastrowid
            session['nom']=user['nom']
            session['user_id'] = user_id
            session['email'] = email
            conn.commit()
            conn.close()
            return redirect(url_for('connecte'))

    else:
        return render_template("register.html")

 return "khra"
@app.route('/connecte')
def connecte() :
    if 'email' in session :
        return render_template('connecte.html')
    else :
        return render_template('index.html')
@app.route('/page_register')
def page_register():
    return render_template('register.html') 

@app.route('/logout')     
def logout():
    session.pop('user', None)  
    return redirect(url_for('home'))


@app.route('/logpage')
def page_login():
    return render_template('login_page.html')
@app.route('/pageannonce')
def pageannonce():
    return render_template('add_annonce.html')
@app.route('/add_annoonce',methods=['POST' ,'GET'])
def add_annonce():
    if request.method == 'POST':
        titre= request.form.get('titre')
        prix=request.form.get('prix')
        description=request.form.get('description')
        image=request.files['image']
        username=session.get('nom')
        if image and image.filename != '':
            filename = secure_filename(image.filename)
            upload_folder = os.path.join(app.static_folder, 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            image_path = os.path.join('uploads', filename).replace("\\", "/") 
            image.save(os.path.join(upload_folder, filename))
        else:
            image_path = os.path.join('static/uploads', 'default.jpg')
        
        conn=db_connection()
        cur=conn.cursor()
        user_id=session.get('user_id')
        if not user_id:
            return "Erreur : utilisateur non connecté", 403
        
        cur.execute(
        "INSERT INTO mes_annonces (titre, prix, description, image,user_id,username) VALUES (%s, %s, %s,%s, %s,%s)",
        (titre, prix, description, image_path,user_id,username)
       )
        
        conn.commit()
        conn.close()
        return redirect(url_for('mes_annonces'))
    return'khra'      

@app.route('/mes_annonces_admin')
def mes_annonces_admin():
    conn = db_connection()
    cur = conn.cursor(dictionary=True)
    print(session)
    cur.execute("SELECT * FROM mes_annonces ORDER BY id DESC")
    ann = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('annonce_etat_admin.html', annonces=ann)


@app.route('/mes_annonces')
def mes_annonces():
    conn = db_connection()
    cur = conn.cursor(dictionary=True)
   
    user_id = session.get('user_id')
    cur.execute("SELECT * FROM mes_annonces WHERE user_id = %s ORDER BY id DESC", (user_id,))
    ann = cur.fetchall()
    cur.close()
    conn.close()
    
        
    return render_template('mes_annonces.html', annonces=ann)

@app.route('/suppannonce') 
def suppannonce():
    annonce_id = request.args.get('id')
    if not annonce_id:
        return "Erreur : ID d'annonce manquant", 400
    
    
    conn = db_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM annonce WHERE id = %s AND user_id = %s", (annonce_id, session['user_id']))
    ann=cur.fetchone()
    
    
    cur.execute("DELETE FROM annonce WHERE id = %s AND user_id = %s", (annonce_id, session['user_id']))
    conn.commit()
    
    cur.close()
    conn.close()
    return redirect(url_for('annonce'))
@app.route('/pagemodif')
def pagemodif():
    return render_template('page-modif.html')
@app.route('/modifannocne', methods=['POST', 'GET'])
def modifannonce():
    if request.method == 'POST':
        annonce_id = request.form.get('id')
        titre = request.form.get('titre')
        prix = request.form.get('prix')
        description = request.form.get('description')
        image = request.files['image']
        
        conn = db_connection()
        cur = conn.cursor()
        
        if image and image.filename != '':
            filename = secure_filename(image.filename)
            upload_folder = os.path.join(app.static_folder, 'uploads')
            os.makedirs(upload_folder, exist_ok=True)
            image_path = os.path.join('uploads', filename).replace("\\", "/") 
            image.save(os.path.join(upload_folder, filename))
        else:
            cur.execute("SELECT image FROM annonce WHERE id = %s", (annonce_id,))
            image_path = cur.fetchone()[0]
        
        cur.execute(
            "UPDATE annonce SET titre=%s, prix=%s, description=%s, image=%s WHERE id=%s AND user_id=%s",
            (titre, prix, description, image_path, annonce_id, session['user_id'])
        )
        
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for('annonce'))
        
    return redirect(url_for('annonce'))
@app.route('/annonce_detail/<int:annonce_id>')
def annonce_detail(annonce_id):
    conn = db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM annonce WHERE id = %s", (annonce_id,))
    ann = cur.fetchone()
    cur.close()
    conn.close()
    
    # Vérifier si l'utilisateur connecté a acheté cette annonce et si elle a été acceptée
    achat_info = None
    if 'user_id' in session:
        conn = db_connection()
        cur2 = conn.cursor(dictionary=True)
        cur2.execute("""
            SELECT * FROM demandes_achat 
            WHERE annonce_id = %s AND acheteur_id = %s AND statut = 1
        """, (annonce_id, session['user_id']))
        achat_info = cur2.fetchone()
        cur2.close()
        conn.close()
    
    # Vérifier les favoris
    conn = db_connection()
    cur2 = conn.cursor(dictionary=True)
    cur2.execute("""
        SELECT * FROM annonce_fav WHERE id_annonce = %s AND user_id = %s
    """, (annonce_id, session['user_id']))
    fav = cur2.fetchone()
    if fav:
        fav = True
    else:
        fav = False
    cur2.close()
    conn.close()
    
    return render_template('annonce_detail.html', annonce=ann, fav=fav, achat_info=achat_info)
@app.route('/favoris/<int:annonce_id>')
def favoris(annonce_id):
    conn=db_connection()
    cur=conn.cursor()
    cur.execute("""
        SELECT * FROM annonce_fav WHERE id_annonce = %s AND user_id = %s
    """, (annonce_id, session['user_id']))
    exists = cur.fetchone()
    
    if not exists:
        cur.execute("""
            INSERT INTO annonce_fav (id_annonce, user_id) VALUES (%s, %s)
        """, (annonce_id, session['user_id']))
        conn.commit()
    
    cur.close()
    conn.close()
    return redirect(url_for('annonce_detail', annonce_id=annonce_id))

@app.route('/pagefav')
def pagefav():
   conn = db_connection()
   cur = conn.cursor(dictionary=True)
   cur.execute("""
         SELECT a.* FROM annonce a
         JOIN annonce_fav af ON a.id = af.id_annonce
         WHERE af.user_id = %s
    """, (session['user_id'],))
   ann= cur.fetchall()
   cur.close()
   return render_template('fav_annonce.html', annonces=ann)
@app.route('/removefav/<int:annonce_id>')
def removefav(annonce_id):
    conn=db_connection()
    cur=conn.cursor()
    cur.execute("""
        DELETE FROM annonce_fav WHERE user_id = %s AND id_annonce = %s
    """, (session['user_id'], annonce_id ))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('annonce_detail', annonce_id=annonce_id))

@app.route('/acheter/<int:annonce_id>')
def acheter(annonce_id):
    conn=db_connection()
    cur2=conn.cursor(dictionary=True)
    cur2.execute("SELECT * FROM annonce WHERE id = %s", (annonce_id,))
    annonce = cur2.fetchone()
    cur2.close()
    cur=conn.cursor()
    cur.execute("INSERT INTO demandes_achat(annonce_id,user_id,acheteur_id,acheteur_nom,statut) VALUES(%s,%s,%s,%s,%s)",(annonce_id,annonce['user_id'],session['user_id'],session['nom'],2))
    conn.commit()
    cur.close()
    cur=conn.cursor()
    cur.execute("UPDATE annonce SET etat = 2 WHERE id = %s",(annonce_id,))
    conn.commit()
    conn.close()
    cur.close()
    return redirect(url_for('annonce_detail', annonce_id=annonce_id))

@app.route('/gotofav')
def gotofav():
    return redirect(url_for('pagefav'))
@app.route('/pagedemande')
def pagedemande():
    return redirect(url_for('mesdemandes'))
@app.route('/mesdemandes')
def mesdemandes():
    if 'user_id' not in session:
        return redirect(url_for('home'))
    
    conn=db_connection()
    cur=conn.cursor(dictionary=True)
    
    
    cur.execute("""
        SELECT da.*, a.titre, a.prix, a.description, a.image, a.username as vendeur_nom, a.etat
        FROM demandes_achat da
        JOIN annonce a ON da.annonce_id = a.id
        WHERE da.user_id = %s
        ORDER BY da.id DESC
    """, (session['user_id'],))
    
    demandes = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('demande.html', demandes=demandes)
@app.route('/acceptdemande/<int:annonce_id>')
def acceptdemande(annonce_id):
    conn=db_connection()
    cur=conn.cursor()
    cur.execute("SELECT * FROM demandes_achat WHERE annonce_id = %s", (annonce_id,))
    demande = cur.fetchone()
    cur.execute("UPDATE demandes_achat SET statut = 1 WHERE annonce_id = %s", (annonce_id,))
    conn.commit() 
    cur.execute("UPDATE annonce SET etat = 1 WHERE id = %s", (annonce_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('mesdemandes'))

@app.route('/refusedemande/<int:annonce_id>')
def refusedemande(annonce_id):
    conn=db_connection()
    cur=conn.cursor()
    cur.execute("UPDATE demandes_achat SET statut = 3 WHERE annonce_id = %s", (annonce_id,))
    conn.commit()
    cur.execute("UPDATE annonce SET etat = 3 WHERE id = %s", (annonce_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('mesdemandes'))

   
@app.route('/recherche', methods=['GET'])
def recherche():
     conn = db_connection()
     cur = conn.cursor(dictionary=True)
     titre=request.args.get('recherche')
     cur.execute("SELECT * FROM annonce WHERE titre LIKE %s ORDER BY id DESC", ('%' + titre + '%',))
     ann = cur.fetchall()
     cur.close()
     conn.close()
     return render_template('annonce.html', annonces=ann)
@app.route('/filtre', methods=['GET'])
def filtre():
     conn = db_connection()
     cur = conn.cursor(dictionary=True)
     min_price=request.args.get('min_price', type=int)
     max_price=request.args.get('max_price', type=int)
     cur.execute("SELECT * FROM annonce WHERE prix BETWEEN %s AND %s ORDER BY id DESC", (min_price, max_price))
     ann = cur.fetchall()
     cur.close()
     conn.close()
     return render_template('annonce.html', annonces=ann)
if __name__ == '__main__':
    app.run(debug=True)
