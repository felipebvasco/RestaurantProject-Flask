from app import app, db, csrf
from flask import render_template, request, session, flash, redirect, url_for
from models import Usuarios
from helpers import FormularioUsuario, FormularioNovoUsuario, checa_admin
from flask_bcrypt import check_password_hash
from views import *

@app.route('/login')
def login():
    form = FormularioUsuario()
    return render_template('login.html', form=form)

@app.route('/autenticar', methods=['POST',])
def autenticar():
    form = FormularioUsuario(request.form)
    usuario = Usuarios.query.filter_by(nickname=form.nickname.data).first()
    senha = check_password_hash(usuario.senha, form.senha.data)
    if usuario:
        if senha:
            session['usuario_logado'] = usuario.nickname
            flash(f'{usuario.nickname} Logado com sucesso!')
            return redirect(url_for('index'))
        else:
            flash('Usuário não logado!')
            return redirect(url_for('login'))
    else:
            flash('Usuário não cadastrado!')
            return redirect(url_for('login'))

@app.route('/logout')
def logout():
    session['usuario_logado'] = None
    flash('Logout efetuado com sucesso')
    return redirect(url_for('index'))

@app.route('/signin')
def signin():
    if checa_admin():
        return redirect(url_for('index'))
    form = FormularioNovoUsuario()
    return render_template('signin.html', form=form)

@app.route('/autenticar_criacao', methods=['POST',])
def autenticar_criacao():
    form = FormularioNovoUsuario(request.form)
    usuario = Usuarios.query.filter_by(nickname=form.nickname.data).first()
    if usuario:
        flash('Esse usuário já está cadastrado')
        return redirect(url_for('login'))
    elif form.senha.data != form.repetirsenha.data:
        flash('As senhas devem ser iguais')
        return redirect(url_for('signin'))
    else:
        nome = form.nome.data
        nickname = form.nickname.data
        senha = form.senha.data
        novo_usuario = Usuarios(nome=nome, nickname=nickname, senha=senha)
        db.session.add(novo_usuario)
        db.session.commit()
        flash('Usuário criado com sucesso')
        return redirect(url_for('login'))

@app.route('/gerenciar_usuarios')
def gerenciar_usuarios():
    if checa_admin():
        return redirect(url_for('index'))
    lista_usuarios = Usuarios.query.order_by(Usuarios.nickname)
    return render_template('gerenciar_usuarios.html', lista=lista_usuarios)

@app.route('/deleta_usuario/<string:nickname>')
def deletar_usuarios(nickname):
    if checa_admin():
        return redirect(url_for('index'))
    Usuarios.query.filter_by(nickname=nickname).delete()
    db.session.commit()
    flash(f'Usuário "{nickname}" deletado com Sucesso!')
    return redirect(url_for('gerenciar_usuarios'))