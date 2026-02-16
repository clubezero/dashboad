from app import base, login_manager
from datetime import datetime
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
      return User.query.get(user_id)

class User(base.Model, UserMixin):
      id = base.Column(base.Integer, primary_key=True)
      nome = base.Column(base.String, nullable=True)
      sobrenome = base.Column(base.String, nullable=True)
      email = base.Column(base.String, nullable=True)
      senha = base.Column(base.String, nullable=True)
      post = base.relationship('Post', backref='user', lazy=True)
      post_comentarios = base.relationship('PostComentario', backref='user', lazy=True)

class Post(base.Model):
      id = base.Column(base.Integer, primary_key=True)
      data = base.Column(base.DateTime, default=datetime.utcnow)
      mensagem = base.Column(base.String, nullable=True)
      imagem = base.Column(base.String, nullable=True, default='default.png')
      user_id = base.Column(base.Integer, base.ForeignKey('user.id'), nullable=True)
      comentario = base.relationship('PostComentario', backref='post', lazy=True)

      def msg_resumo(self):
            return f"{self.mensagem[:10]} ..."
      
class PostComentario(base.Model):
      id = base.Column(base.Integer, primary_key=True)
      data = base.Column(base.DateTime, default=datetime.utcnow)
      comentario = base.Column(base.String, nullable=True)
      user_id = base.Column(base.Integer, base.ForeignKey('user.id'), nullable=True)
      post_id = base.Column(base.Integer, base.ForeignKey('post.id'), nullable=True)

      

class Contacto(base.Model):
      id = base.Column(base.Integer, primary_key=True)
      nome = base.Column(base.String, nullable=True)
      email = base.Column(base.String, nullable=True)
      assunto = base.Column(base.String, nullable=True)
      mensagem = base.Column(base.String, nullable=True)
      data = base.Column(base.DateTime, default=datetime.utcnow)
      respondido = base.Column(base.Integer, default=0)
