from app import base,bcrypt, aplication
from app.models import Contacto, User, Post, PostComentario
from flask_wtf import FlaskForm
from wtforms import SubmitField, StringField,PasswordField, FileField
from wtforms.validators import data_required, Email,EqualTo,ValidationError

## para trabalhar com arquivos (os) - para salvar (secure_filename)- para deixar o nome seguro
#substitui caracters especias

import os
from werkzeug.utils import secure_filename



class UserForm(FlaskForm):
    nome = StringField('Nome', validators=[data_required()])
    sobrenome = StringField('Sobrenome', validators=[data_required()])
    email = StringField('E-Mail', validators=[data_required(), Email()])
    senha = PasswordField('Palavra-Passe', validators=[data_required()])
    conf_senha = PasswordField('Confirmar Palavra-Passe', validators=[data_required(),EqualTo('senha')])
    btn = SubmitField('Cadastar')

    def validade_email(self, email):
        if User.query.filter(email=email.data).first():
            return ValidationError('User exists')
        
    def save(self):
        senha = bcrypt.generate_password_hash(self.senha.data).decode('utf-8')
        user = User(
            nome = self.nome.data,
            sobrenome = self.sobrenome.data,
            email = self.email.data,
            senha = senha
        )

        base.session.add(user)
        base.session.commit()
        return user


class LoginForm(FlaskForm):
    email = StringField('E-Mail', validators=[data_required(), Email()])
    senha = StringField('Senha', validators=[data_required()])
    btn = SubmitField('Login')

    def login(self):
        user = User.query.filter_by(email=self.email.data).first()
        if user:
            if bcrypt.check_password_hash(user.senha, self.senha.data.encode('utf-8')):
                return user
            else:
                raise Exception('Senha incorreta')
        else:
            raise Exception('Nao exist esse usuario')


class ContactoForm(FlaskForm):
    nome = StringField('Nome', validators=[data_required()])
    email = StringField('E-Mail', validators=[data_required(), Email()])
    assunto = StringField('Assunto', validators=[data_required()])
    mensagem = StringField('Mensagem', validators=[data_required()])
    btn = SubmitField('Envir')


    def save(self):
        contacto = Contacto(
            nome = self.nome.data,
            email = self.email.data,
            assunto = self.assunto.data,
            mensagem = self.mensagem.data
        )

        base.session.add(contacto)
        base.session.commit()        



class PostForm(FlaskForm):
    mensagem = StringField('Mensagem', validators=[data_required()])
    imagem = FileField('Imagem', validators=[data_required()])
    btn = SubmitField('Envir')

    def save(self, user_id):
        imagem = self.imagem.data
        secure = secure_filename(imagem.filename)
        post = Post(
            mensagem = self.mensagem.data,
            user_id = user_id,
            imagem = secure
        )
        caminho = os.path.join(
            os.path.abspath(os.path.dirname(__file__)),   #Pegar a pasta do projeto
            aplication.config['UPLOAD_FILES'],            #Definir a pasta que configuramos para o uploads
            'post',                                       #A pasta que esta o post
            secure
        )
        imagem.save(caminho)
        base.session.add(post)
        base.session.commit()

class PostComentarioForm(FlaskForm):
    comentario = StringField('Comentario', validators=[data_required()])
    btn = SubmitField('Envir')

    def save(self, user_id, post_id):
        posc = PostComentario(
            comentario = self.comentario.data,
            user_id = user_id,
            post_id = post_id
        )
        base.session.add(posc)
        base.session.commit()