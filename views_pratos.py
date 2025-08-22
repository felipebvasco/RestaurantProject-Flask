from app import app, db, csrf
from flask import render_template, request, session, flash, redirect, url_for
from models import Pratos
from helpers import FormularioPrato, recupera_imagem_prato, deleta_arquivo_prato, checa_admin, checa_gerente
import time
from views import *
@app.route('/pratos')
def pratos():
    lista_pratos = Pratos.query.order_by(Pratos.id)
    return render_template('pratos.html', pratos=lista_pratos)

@app.route('/pratos_edit')
def pratologado():
    if checa_gerente():
        return redirect(url_for('index'))
    lista_pratos = Pratos.query.order_by(Pratos.id)
    return render_template('pratoslogado.html', pratos=lista_pratos)

@app.route('/pratos/edit/<int:id>')
def editar_prato(id):
    if checa_gerente():
        return redirect(url_for('index'))
    prato = Pratos.query.filter_by(id=id).first()
    form = FormularioPrato()
    form.nome.data = prato.nome
    form.proteina.data = prato.proteina
    form.origem.data = prato.origem
    form.peso.data = prato.peso
    form.preco.data = prato.preco
    capa_jogo = recupera_imagem_prato(id)

    return render_template('editarprato.html', id=id, capa_jogo=capa_jogo, form=form)

@app.route('/aualizar_prato', methods=['POST',])
def atualizar_prato():
    form = FormularioPrato(request.form)
    prato = Pratos.query.filter_by(id=request.form['id']).first()
    
    prato.nome = form.nome.data
    prato.proteina = form.proteina.data
    prato.peso = form.peso.data
    prato.origem = form.origem.data
    prato.preco = form.preco.data

    db.session.add(prato)
    db.session.commit()

    arquivo = request.files['arquivo']
    upload_path = app.config['UPLOAD_PATH']
    timestamp = time.time()
    deleta_arquivo_prato(prato.id)
    arquivo.save(f'{upload_path}/capa-prato{prato.id}-{timestamp}.jpg')

    return redirect(url_for('pratos'))

@app.route('/deletar_prato/<int:id>')
def deletar_prato(id):
    if checa_gerente():
        return redirect(url_for('index'))
    Pratos.query.filter_by(id=id).delete()
    db.session.commit()
    flash(f'Prato Tirado do Cardápio!')
    return redirect(url_for('pratologado'))

@app.route('/novo_prato', methods=['POST', 'GET'])
def novo_prato():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        flash('Necessário fazer login')
        return redirect(url_for('login'))
    form = FormularioPrato()
    return render_template('novo_prato.html', form=form)

@app.route('/criar_prato', methods=['POST',])
def criar_prato():
    form = FormularioPrato(request.form)

    if not form.validate_on_submit():
        return redirect(url_for('novo_prato'))
    
    nome = form.nome.data
    proteina = form.proteina.data
    peso = form.peso.data
    origem = form.origem.data
    preco = form.preco.data

    prato = Pratos.query.filter_by(nome=nome).first()

    if prato:
        flash('Prato já existente!')
        return redirect(url_for('index'))
        
    novo_prato = Pratos(nome=nome, proteina=proteina, peso=peso, origem=origem, preco=preco)
    db.session.add(novo_prato)
    db.session.commit()

    arquivo = request.files['arquivo']
    upload_path = app.config['UPLOAD_PATH']
    timestamp = time.time()
    arquivo.save(f'{upload_path}/capa-prato{novo_prato.id}-{timestamp}.jpg')
   
    return redirect(url_for('index'))
