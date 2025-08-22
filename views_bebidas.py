from app import app, db, csrf
from flask import render_template, request, session, flash, redirect, url_for
from models import Bebidas
from helpers import FormularioBebida, recupera_imagem_bebida, deleta_arquivo_bebida, checa_admin, checa_gerente
import time
from views import *

@app.route('/bebidas')
def bebidas():
    lista_bebidas = Bebidas.query.order_by(Bebidas.id)
    return render_template('bebidas.html', bebidas=lista_bebidas)

@app.route('/bebidas_edit')
def bebidaslogada():
    if checa_gerente():
        return redirect(url_for('index'))
    lista_bebidas = Bebidas.query.order_by(Bebidas.id)
    return render_template('bebidaslogado.html', bebidas=lista_bebidas)

@app.route('/bebidas/edit/<int:id>')
def editar_bebida(id):
    if checa_gerente():
        return redirect(url_for('index'))
    bebida = Bebidas.query.filter_by(id=id).first()
    form = FormularioBebida()
    form.nome.data = bebida.nome
    form.base.data = bebida.base
    form.tamanho.data = bebida.tamanho
    form.preco.data = bebida.preco
    capa_jogo = recupera_imagem_bebida(id)
    return render_template('editarbebida.html', id=id, capa_jogo=capa_jogo, form=form)

@app.route('/atualizar_bebida', methods=['POST',])
def atualizar_bebida():
    form = FormularioBebida(request.form)
    bebida = Bebidas.query.filter_by(id=request.form['id']).first()

    bebida.nome = form.nome.data
    bebida.base = form.base.data
    bebida.tamanho = form.tamanho.data
    bebida.preco = form.preco.data
    bebida.alcool = request.form['alcool']

    db.session.add(bebida)
    db.session.commit()

    arquivo = request.files['arquivo']
    upload_path = app.config['UPLOAD_PATH']
    timestamp = time.time()
    deleta_arquivo_bebida(bebida.id)
    arquivo.save(f'{upload_path}/capa-bebida{bebida.id}-{timestamp}.jpg')

    return redirect(url_for('bebidas'))

@app.route('/deletar_bebida/<int:id>')
def deletar_bebida(id):
    if checa_gerente():
        return redirect(url_for('index'))
    Bebidas.query.filter_by(id=id).delete()
    db.session.commit()
    flash(f'Bebida Tirada do Cardápio!')
    return redirect(url_for('bebidaslogada'))

@app.route('/nova_bebida')
def nova_bebida():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        flash('Necessário fazer login')
        return redirect(url_for('login'))
    form = FormularioBebida()
    return render_template('nova_bebida.html', form=form)

@app.route('/criar_bebida', methods=['POST',])
def criar_bebida():
    form = FormularioBebida(request.form)
    
    nome = form.nome.data
    base = form.base.data
    tamanho = form.tamanho.data
    preco = form.preco.data
    alcool = request.form['alcool']
    
    bebida = Bebidas.query.filter_by(nome=nome).first()

    if bebida:
        flash('Bebida já existente!')
        return redirect(url_for('index'))
    
    nova_bebida = Bebidas(nome=nome, base=base, tamanho=tamanho, alcool=alcool, preco=preco)
    db.session.add(nova_bebida)
    db.session.commit()

    arquivo = request.files['arquivo']
    upload_path = app.config['UPLOAD_PATH']
    timestamp = time.time()
    arquivo.save(f'{upload_path}/capa-bebida{nova_bebida.id}-{timestamp}.jpg')

    return redirect(url_for('index'))