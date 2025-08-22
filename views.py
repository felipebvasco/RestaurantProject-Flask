from app import app, db, csrf
from flask import render_template, request, session, flash, redirect, url_for, send_from_directory
from models import Pratos, Bebidas, Usuarios
from helpers import recupera_imagem_prato, recupera_imagem_bebida, deleta_arquivo_prato, deleta_arquivo_bebida, FormularioBebida, FormularioPrato

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quemsomos')
def quem_somos():
    return render_template('quemsomos.html')

@app.route('/uploads/<nome_arquivo>')
def imagem(nome_arquivo):
    return send_from_directory('uploads', nome_arquivo)

@app.route('/cardapio')
def cardapio():
    lista_pratos = Pratos.query.order_by(Pratos.id)
    lista_bebidas = Bebidas.query.order_by(Bebidas.id)
    lista_id_prato = []
    list_id_bebidas = []
    for id in range(0, 1000):
        item = recupera_imagem_prato(id)
        lista_id_prato.append(item)
    for idb in range(0, 1000):
        itemb = recupera_imagem_bebida(idb)
        list_id_bebidas.append(itemb)
    #capa_bebida = recupera_imagem_bebida()
    return render_template('cardapio.html', pratos=lista_pratos, bebidas=lista_bebidas, lista1=lista_id_prato, lista2=list_id_bebidas)