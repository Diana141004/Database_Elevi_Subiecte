from flask import Flask, render_template, url_for, redirect
from flask_sqlalchemy import SQLAlchemy
from forms import RezultateForm, EleviForm, SubiecteForm

app = Flask(__name__)
#mysql+driver://user:parola@host/nume_baza_de_date
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:asdasd@localhost/elevi_subiecte'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #opreste avertizare
app.config['SECRET_KEY'] = 'o_cheie_foarte_secreta_si_grea'
db = SQLAlchemy(app) #initializez baza de date

class Elev(db.Model):
    __tablename__ = 'elevi'
    idelev = db.Column(db.Integer, primary_key=True)
    nume = db.Column(db.String(100))
    prenume = db.Column(db.String(100))
    clasa = db.Column(db.String(10))
    email = db.Column(db.String(100))

    def __repr__(self):
        return f'<Elev {self.nume}>'


class Subiect(db.Model):
    __tablename__ = 'subiecte'
    idsubiect = db.Column(db.Integer, primary_key=True)
    materie = db.Column(db.String(100))
    profesor = db.Column(db.String(100))

    def __repr__(self):
        return f'<Subiect {self.materie}>'


class Rezultat(db.Model):
    __tablename__ = 'rezultate'

    idrezultat = db.Column(db.Integer, primary_key=True)
    idelev = db.Column(db.Integer, db.ForeignKey('elevi.idelev'))
    idsubiect = db.Column(db.Integer, db.ForeignKey('subiecte.idsubiect'))
    data_examen = db.Column(db.String(20))
    nota = db.Column(db.String(10))
    feedback_profesor = db.Column(db.String(255))

    def __repr__(self):
        return f'<Rezultat ID: {self.idrezultat}>'


def get_class(table_name:str):
    table_map = {
        "elevi": Elev,
        "subiecte": Subiect,
        "rezultate": Rezultat
    }

    return table_map.get(table_name)


@app.route('/')
def home():
   return render_template('index.html')

@app.route('/elevi')
def show_elevi():
    result = db.session.execute(db.select(Elev))
    elevi = result.scalars().all()
    return render_template('show_elevi.html', elevi = elevi)

@app.route('/subiecte')
def show_subiecte():
    result = db.session.execute(db.select(Subiect))
    subiecte = result.scalars().all()
    return render_template('show_subiecte.html', subiecte = subiecte)

@app.route('/rezultate')
def show_rezultate():
    result = db.session.execute(db.select(Rezultat))
    rezultate = result.scalars().all()
    return render_template('show_rezultate.html', rezultate = rezultate)

@app.route('/stergere/<int:id_element>/<string:element_name>')
def delete_element(id_element, element_name):
    element = get_class(element_name)
    if element is None:
        return f"Eroare: Tabelul '{element_name}' nu există sau nu e permis la ștergere.", 404
    post_to_delete = db.get_or_404(element, id_element)
    try:
        db.session.delete(post_to_delete)
        db.session.commit()
    except Exception as e:
        return f"Nu s-a putut șterge. Eroare DB: {e}", 500
    return redirect(url_for(f'show_{element_name}'))

@app.route('/add_rezultat', methods = ['GET', 'POST'])
def adauga_rezultat():
    form = RezultateForm()

    elevi = Elev.query.all()
    subiecte = Subiect.query.all()

    form.idelev.choices = [(e.idelev, f"{e.nume} {e.prenume} (Clasa {e.clasa})") for e in elevi]
    form.idsubiect.choices = [(s.idsubiect, f"{s.materie} - {s.profesor}") for s in subiecte]

    if form.validate_on_submit():
        rezultat_nou = Rezultat(
            idelev = form.idelev.data,
            idsubiect = form.idsubiect.data,
            nota = form.nota.data,
            feedback_profesor = form.feedback_profesor.data,
            data_examen = form.data_examen.data
        )

        db.session.add(rezultat_nou)
        db.session.commit()
        return redirect(url_for('show_rezultate'))
    return render_template('adauga_rezultat.html', form = form, modified = False)

@app.route("/add_elev", methods = ['GET','POST'])
def adauga_elev():
    form = EleviForm()

    if form.validate_on_submit():
        elev_nou = Elev(
            nume = form.nume.data,
            prenume = form.prenume.data,
            clasa = form.clasa.data,
            email = form.email.data
        )

        db.session.add(elev_nou)
        db.session.commit()
        return redirect(url_for('show_elevi'))
    return render_template('adauga_elev.html', form = form, modified = False)

@app.route("/add_subiect", methods = ['GET','POST'])
def adauga_subiect():
    form = SubiecteForm()

    if form.validate_on_submit():
        subiect_nou = Subiect(
            materie = form.materie.data,
            profesor = form.profesor.data
        )

        db.session.add(subiect_nou)
        db.session.commit()
        return redirect(url_for('show_subiecte'))
    return render_template('adauga_subiect.html', form = form, modified = False)

@app.route("/change_elev/<int:id_elev>", methods = ['GET', 'POST'])
def modifica_elev(id_elev):
    elev =db.get_or_404(Elev, id_elev)
    edit_form = EleviForm(
        nume = elev.nume,
        prenume = elev.prenume,
        clasa = elev.clasa,
        email = elev.email
    )

    if edit_form.validate_on_submit():
        elev.nume = edit_form.nume.data,
        elev.prenume = edit_form.prenume.data,
        elev.clasa = edit_form.clasa.data,
        elev.email = edit_form.email.data
        db.session.commit()
        return render_template('adauga_elev.html', modified = True)
    return render_template('adauga_elev.html', modified = False, form = edit_form)

@app.route("/change_subiect/<int:id_subiect>", methods = ['GET', 'POST'])
def modifica_subiect(id_subiect):
    subiect =db.get_or_404(Subiect, id_subiect)
    edit_form = SubiecteForm(
        materie = subiect.materie,
        profesor = subiect.profesor,
    )

    if edit_form.validate_on_submit():
        subiect.materie = edit_form.materie.data,
        subiect.profesor = edit_form.profesor.data,
        db.session.commit()
        return render_template('adauga_subiect.html', modified = True)
    return render_template('adauga_subiect.html', modified = False, form = edit_form)

@app.route("/change_rezultat/<int:id_rezultat>", methods = ['GET', 'POST'])
def modifica_rezultat(id_rezultat):
    rezultat = db.get_or_404(Rezultat, id_rezultat)
    elevi = Elev.query.all()
    subiecte = Subiect.query.all()

    edit_form = RezultateForm(obj=rezultat)

    edit_form.idelev.choices = [(e.idelev, f"{e.nume} {e.prenume} (Clasa {e.clasa})") for e in elevi]
    edit_form.idsubiect.choices = [(s.idsubiect, f"{s.materie} - {s.profesor}") for s in subiecte]

    if edit_form.validate_on_submit():
        rezultat.idelev = edit_form.idelev.data,
        rezultat.idsubiect = edit_form.idsubiect.data,
        rezultat.nota = edit_form.nota.data,
        rezultat.feedback_profesor= edit_form.feedback_profesor.data,
        rezultat.data_examen = edit_form.data_examen.data
        db.session.commit()
        return render_template('adauga_rezultat.html', modified=True)
    return render_template('adauga_rezultat.html', modified=False, form=edit_form)


if __name__ == '__main__':
    app.run(debug=True)