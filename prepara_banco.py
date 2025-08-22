import mysql.connector
from mysql.connector import errorcode
from flask_bcrypt import generate_password_hash

print('Conectando...')
try:
    conn = mysql.connector.connect(
    host='127.0.0.1',
    user='root',
    password=''
    )
except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print("Existe algo errado no nome de usuário ou senha")
    else:
        print(err)

cursor = conn.cursor()

cursor.execute("DROP DATABASE IF EXISTS `restaurantefelipe`;")

cursor.execute("CREATE DATABASE `restaurantefelipe`;")

cursor.execute("USE `restaurantefelipe`;")

# criando tabelas
TABLES = {}
TABLES['Pratos'] = ('''
    CREATE TABLE `pratos` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `nome` varchar(50) NOT NULL,
    `proteina` varchar(15) NOT NULL,
    `peso` int(4) NOT NULL,
    `origem` varchar(20) NOT NULL,
    `preco` float(3.2) NOT NULL,
    PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin;''')

TABLES['Bebidas'] = ('''
    CREATE TABLE `bebidas` (
    `id` int(11) NOT NULL AUTO_INCREMENT,
    `nome` varchar(50) NOT NULL,
    `base` varchar(20) NOT NULL,
    `tamanho` int(4) NOT NULL,
    `alcool` int(1) NOT NULL,
    `preco` float(3.2) NOT NULL,
    PRIMARY KEY (`id`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin;''')

TABLES['Usuarios'] = ('''
    CREATE TABLE `usuarios` (
    `nome` varchar(30) NOT NULL,
    `nickname` varchar(10) NOT NULL,
    `senha` varchar(100) NOT NULL,
    PRIMARY KEY (`nickname`)
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8 COLLATE=utf8_bin;''')

for tabela_nome in TABLES:
    tabela_sql = TABLES[tabela_nome]
    try:
        print(f'Criando tabela {tabela_nome}', end=' ')
        cursor.execute(tabela_sql)
    except mysql.connector.Error as err:
        if err.errno == errorcode.ER_TABLE_EXISTS_ERROR:
            print('Já existe')
        else:
            print(err.msg)
    else: print('OK')

# Inserindo usuarios
usuario_sql = 'INSERT INTO usuarios (nome, nickname, senha) VALUES (%s, %s, %s )'
usuarios = [
    ("Felipe Vasconcelos", "lipefe", generate_password_hash("1312").decode('utf-8')),#generate_password_hash("1312").decode('utf-8'))
    ("Michelle Naomi", "dsdorix", generate_password_hash("2106").decode('utf-8')),#generate_password_hash("2106").decode('utf-8'))
    ("Administrador", "admin", generate_password_hash("admin").decode('utf-8'))#generate_password_hash("admin").decode('utf-8'))
]
cursor.executemany(usuario_sql, usuarios)

cursor.execute('select * from restaurantefelipe.usuarios')
print(' -------------  Usuários:  -------------')
for user in cursor.fetchall():
    print(user[1])



#inserindo pratos
pratos_sql = 'INSERT INTO pratos (nome, proteina, peso, origem, preco) VALUES (%s, %s, %s, %s, %s)'
pratos = [
    ('Yakisoba', 'Vaca e Frango', '500', 'Chinesa', '45.99'),
    ('Feijoada', 'Porco', '700', 'Brasileira', '65.99'),
    ('Croissant', 'N/A', '200', 'Francês', '14.99')
]
cursor.executemany(pratos_sql, pratos)

cursor.execute('select * from restaurantefelipe.pratos')
print(' -------------  Pratos:  -------------')
for prato in cursor.fetchall():
    print(prato[1])



#inserindo Bebidas
bebidas_sql = 'INSERT INTO bebidas (nome, base, tamanho, alcool, preco) VALUES (%s, %s, %s, %s, %s)'
bebidas = [
    ('Chocolate Quente', 'Leite', '200', '0', '10.00'),
    ('Caipirinha', 'Cachaça ou Vodka', '300', '1', '25.99'),
    ('PinkPanther', 'Leite de Coco', '200', '0', '18.99')
]
cursor.executemany(bebidas_sql, bebidas)

cursor.execute('select * from restaurantefelipe.bebidas')
print(' -------------  Bebidas:  -------------')
for bebida in cursor.fetchall():
    print(bebida[1])

#commitando se não nada tem efeito
conn.commit()

cursor.close()
conn.close()
