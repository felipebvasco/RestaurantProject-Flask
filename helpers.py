import os
from app import app
from flask_wtf import FlaskForm
from wtforms import validators, StringField, PasswordField, FloatField, IntegerField, SubmitField
from flask import session, redirect, url_for, flash

class FormularioPrato(FlaskForm):
    nome = StringField('Nome do Prato', [validators.DataRequired(), validators.Length(min=1, max=50)])
    proteina = StringField('Proteina do Prato', [validators.DataRequired(), validators.Length(min=1, max=15)])
    peso = IntegerField('Peso do Prato', [validators.DataRequired()])
    origem = StringField('Culinária Originária', [validators.DataRequired(), validators.Length(min=1, max=20)])
    preco = FloatField('Preço do Prato', [validators.DataRequired()])
    salvar = SubmitField('Salvar')

class FormularioBebida(FlaskForm):
    nome = StringField('Nome da Bebida', [validators.DataRequired(), validators.Length(min=1, max=50)])
    base = StringField('Base da Bebida', [validators.DataRequired(), validators.Length(min=1, max=20)])
    tamanho = IntegerField('Tamanho da Bebida', [validators.DataRequired()])
    preco = FloatField('Preço da Bebida', [validators.DataRequired()])
    salvar = SubmitField('Salvar')

class FormularioUsuario(FlaskForm):
    nickname = StringField('Nickname', [validators.DataRequired(), validators.Length(min=1, max=10)])
    senha = PasswordField('Senha', [validators.DataRequired(), validators.Length(min=1, max=100)])
    login = SubmitField('Login')

class FormularioNovoUsuario(FlaskForm):
    nome = StringField('Nome do Usuário:', [validators.DataRequired(), validators.Length(min=1, max=30)])
    nickname = StringField('Nickname:', [validators.DataRequired(), validators.Length(min=1, max=10)])
    senha = PasswordField('Senha:', [validators.DataRequired(), validators.Length(min=1, max=100)])
    repetirsenha = PasswordField('Repetir Senha:', [validators.DataRequired(), validators.Length(min=1, max=100)])
    cadastrar = SubmitField('Cadastrar')

def recupera_imagem_prato(id):
    for nome_arquivo in os.listdir(app.config['UPLOAD_PATH']):
        if f'capa-prato{id}' in nome_arquivo:
            return nome_arquivo
    return 'capa_padrao.jpg'

def recupera_imagem_bebida(id):
    for nome_arquivo in os.listdir(app.config['UPLOAD_PATH']):
        if f'capa-bebida{id}' in nome_arquivo:
            return nome_arquivo
    return 'capa_padrao.jpg'

def deleta_arquivo_prato(id):
    arquivo = recupera_imagem_prato(id)
    if arquivo != 'capa_padrao.jpg':
        os.remove(os.path.join(app.config['UPLOAD_PATH'], arquivo))

def deleta_arquivo_bebida(id):
    arquivo = recupera_imagem_bebida(id)
    if arquivo != 'capa_padrao.jpg':
        os.remove(os.path.join(app.config['UPLOAD_PATH'], arquivo))

def checa_gerente():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        flash('vose naun podi burro!')
        return True

def checa_admin():
    if session['usuario_logado'] != 'admin':
        flash('Somente o Administrador pode acessar essa página')
        return True