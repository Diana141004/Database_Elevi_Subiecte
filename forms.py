from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, SelectField
from wtforms.validators import DataRequired, Email
from flask_ckeditor import CKEditorField

class EleviForm(FlaskForm):
    nume = StringField("Nume Elev", validators = [DataRequired(message = "Campul este obligatoriu!")])
    prenume = StringField("Prenume Elev", validators = [DataRequired(message = "Campul este obligatoriu!")])
    clasa = StringField("Clasa", validators = [DataRequired(message = "Campul este obligatoriu!")])
    email = StringField('Email', validators= [DataRequired(message = "Campul este obligatoriu!"), Email(message = "Introduce o adresa de email valida!")])
    submit = SubmitField("Adauga elevul")

class SubiecteForm(FlaskForm):
    materie = StringField("Materie", validators = [DataRequired(message = "Campul este obligatoriu!")])
    profesor = StringField("Profesor", validators = [DataRequired(message = "Campul este obligatoriu!")])
    submit = SubmitField("Adauga subiectul")

class RezultateForm(FlaskForm):
    idelev = SelectField('Selectează Elevul', coerce=int, validators=[DataRequired()])
    idsubiect = SelectField('Selectează Subiectul', coerce=int, validators=[DataRequired()])

    nota = StringField('Nota', validators=[DataRequired()])
    data_examen = StringField('Data Examen', validators=[DataRequired()])
    feedback_profesor = StringField('Feedback')
    submit = SubmitField('Adaugă Rezultat')