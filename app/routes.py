from app import aplication
from app.forms import ContactoForm, UserForm,LoginForm, PostForm, PostComentarioForm
from app.models import Contacto, User, Post
from flask import render_template, url_for, redirect, request
from flask_login import login_user, logout_user, current_user,login_required






@aplication.route('/', methods=['GET', 'POST'])
def home():
    context ={}
    form = LoginForm()
    if form.validate_on_submit():
        user = form.login()
        login_user(user, remember=True)

    return render_template('index.html', context=context, form=form)


@aplication.route('/cadastar/', methods=['GET', 'POST'])
def cadastrar():
    form = UserForm()
    if form.validate_on_submit():
        user = form.save()
        login_user(user, remember=True)
        return redirect(url_for('home')) 
    return render_template('cadastro.html', form=form)

@aplication.route('/sair/')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))


@aplication.route('/post/news/', methods=['GET', 'POST'])
@login_required
def postnews():
    form = PostForm()
    if form.validate_on_submit():
        form.save(current_user.id)
        return redirect(url_for('home')) 
    return render_template('post_novo.html', form=form)


@aplication.route('//post/list/')
@login_required
def postList():
    post = Post.query.all()
    return render_template('postlist.html', post=post)

@aplication.route('/post/<int:id>/',methods=['GET', 'POST'])
@login_required
def PostDetail(id):
    post = Post.query.get(id)
    form = PostComentarioForm()
    if form.validate_on_submit():
        form.save(current_user.id, id)
        return redirect(url_for('PostDetail', id=id))
    return render_template('post.html', post=post, form=form)


@aplication.route('/contacto/', methods=['POST', 'GET'])
@login_required
def contacto():
    form = ContactoForm()
    context ={}
    if form.validate_on_submit():
        form.save()
        return redirect(url_for('home'))
    return render_template('contacto.html', context=context, form=form)

@aplication.route('/contacto/list/')
@login_required
def contactoAll():
    if current_user.id == 1: return redirect(url_for('home'))
    if request.method == 'GET':
        pesquisa = request.args.get('pesquisar', '')
    dados = Contacto.query.order_by('nome')
    if pesquisa != '':
        dados = dados.filter_by(nome=pesquisa)
    context ={'dados': dados.all()}
    return render_template('contacto_list.html',context=context)


@aplication.route('/contacto/<int:id>')
@login_required
def contactoId(id):
    obj = Contacto.query.get(id)

    return render_template('contactoetalhe.html', obj=obj)