from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FileField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from inspin.models import User

class FormLogin(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])  
    button_confirm = SubmitField("Login")

class FormCreateAccount(FlaskForm):
    email = StringField("E-mail", validators=[DataRequired(), Email()])
    username = StringField("Username", validators=[DataRequired()])    
    password = PasswordField("Password", validators=[DataRequired(), Length(6, 20)])
    confirm_password = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo("password")])
    button_confirm = SubmitField("Create Account")
    
    def validate_email(self, email): 
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError("Email already registered, please log in to continue.")
    
class FormPhoto(FlaskForm):
    photo = FileField("Photo", validators=[DataRequired()])
    button_confirm = SubmitField("Send")