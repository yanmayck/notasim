# ==============================================================================
# 🎓 AULA MAGNA: O SISTEMA DE AUTENTICAÇÃO (Auth)
# ==============================================================================
#
# ANTES DE TUDO: COMO FUNCIONA UM LOGIN MODERNO? 🔐
#
# Antigamente (Session-based):
# 1. Usuário logava.
# 2. Servidor criava um arquivo na memória "Usuário Yan está logado".
# 3. Se o servidor reiniciasse, todo mundo deslogava. Era difícil escalar.
#
# Hoje (Token-based / JWT):
# 1. Usuário manda senha.
# 2. Servidor verifica no banco. Se bater, o servidor ASSINA um papel (Token).
#    - No papel diz: "Este é o Yan. Vale por 1 hora. Assinado: Servidor".
# 3. O servidor NÃO guarda nada na memória. Ele entrega o papel pro usuário.
# 4. Na próxima requisição, o usuário mostra o papel. O servidor só confere a assinatura.
#    - Se a assinatura for válida, ele deixa entrar. Pura matemática, zero memória RAM.
#
# ------------------------------------------------------------------------------
# 📚 ENTENDENDO OS IMPORTS (O que vamos usar pra construir isso?)
# ------------------------------------------------------------------------------

from typing import Optional
# Optional: Pra dizer que algo pode ser nulo (None).
# Ex: request: Optional[Request] -> Pode vir o request ou pode vir nada.

from fastapi import Depends, Request
# Depends: O Garçom (Injeção de Dependência). Já falamos dele.
# Request: Objeto que contém os dados da conexão (IP do usuário, navegador, etc).

from fastapi_users import BaseUserManager, FastAPIUsers, UUIDIDMixin
# BaseUserManager: A classe mãe que sabe resetar senha, confirmar email, bloquear usuário.
# FastAPIUsers: A "cola" que junta tudo e cria as rotas (/login, /register).
# UUIDIDMixin: (Explicação Importante Abaixo 👇)

from fastapi_users.authentication import (
    AuthenticationBackend,
    BearerTransport,
    JWTStrategy,
)
# AuthenticationBackend: O Porteiro que barra quem não tem crachá.
# BearerTransport: O método de entrega do crachá (via Cabeçalho HTTP "Bearer ...").
# JWTStrategy: A lógica matemática que gera e valida o crachá (Token).

from fastapi_users.db import SQLAlchemyUserDatabase
# O tradutor que ensina o FastAPI Users a falar com nosso banco SQLAlchemy.

from app.core.config import settings
# Nossas configurações (onde está a chave secreta pra assinar o token).

from app.db.session import get_user_db
# A função que pega a sessão do banco.

from app.models.user import User
# A planta da nossa tabela de usuários.

import uuid
# Biblioteca padrão do Python pra gerar IDs únicos (Universally Unique Identifiers).

# ------------------------------------------------------------------------------
# 🌊 CAMADA 1: O GERENTE DE USUÁRIOS (UserManager)
#
# TEORIA:
# O "Gerente" não cuida do login. Ele cuida da vida do cadastro.
# - "Esqueci a senha" -> Gerente resolve.
# - "Confirmar email" -> Gerente resolve.
# - "Validar se a senha é forte" -> Gerente resolve.
#
# HERANÇA MISTERIOSA: (UUIDIDMixin, BaseUserManager)
#
# 1. O que é um MIXIN? (UUIDIDMixin)
#    Imagine que você tem uma classe "Carro".
#    Você quer adicionar rádio nele. Você não cria um "CarroComRadio".
#    Você cria um módulo "RadioMixin" que só tem funções de rádio.
#    E aí você faz: class MeuCarro(RadioMixin, Carro).
#    O "Mixin" serve pra INJETAR funcionalidades prontas sem mexer na classe pai.
#    -> O UUIDIDMixin injeta a lógica de "Como lidar com IDs que são UUIDs" dentro do Manager.
#
# 2. BaseUserManager[User, uuid.UUID]:
#    Isso é "Generics". Estamos dizendo: "BaseUserManager, você vai cuidar de objetos do tipo 'User' e os IDs deles são do tipo 'uuid.UUID'".
#
# 🔴 SEU PRIMEIRO DESAFIO:
# Agora que você entendeu que o Mixin ensina a lidar com UUID e o Manager cuida da burocracia...
#
# 1. Crie a classe `UserManager`.
# 2. Ela deve herdar de `UUIDIDMixin` (tem que vir primeiro!) e `BaseUserManager[User, uuid.UUID]`.
# 3. Dentro dela, defina `reset_password_token_secret = settings.SECRET_KEY`.
#    (Usamos a mesma chave secreta pra assinar o link de "esqueci minha senha").
#
# [ESCREVA SUA CLASSE AQUI]



# ------------------------------------------------------------------------------
# 🌊 CAMADA 2: A FÁBRICA DE GERENTES
#
# TEORIA:
# O FastAPI roda tudo em paralelo (async). Se 1000 pessoas tentarem logar,
# não podemos usar o mesmo objeto UserManager pra todo mundo (daria conflito de dados).
# Precisamos criar um NOVO UserManager para cada requisição.
#
# 🔴 DESAFIO:
# Crie a função `get_user_manager` que usa o `Depends` para pegar o banco de dados (`user_db`).
# Ela deve retornar (yield) uma NOVA instância do seu `UserManager`.
#
# [ESCREVA SUA FUNÇÃO AQUI]



# ------------------------------------------------------------------------------
# 🌊 CAMADA 3: ESTRATÉGIA JWT (A Caneta Dourada)
#
# TEORIA:
# O JWT (JSON Web Token) precisa ser ASSINADO.
# Se eu mudar "id: 1" para "id: 2" no token, a assinatura (hash) muda completamente.
# O servidor pega a `SECRET_KEY`, refaz a conta e vê que não bate. Token rejeitado.
# É por isso que o JWT é seguro mesmo passando na mão do cliente.
#
# 🔴 DESAFIO:
# Crie a função `get_jwt_strategy`.
# Ela deve retornar `JWTStrategy` configurado com:
# - secret: A chave mestra (`settings.SECRET_KEY`).
# - lifetime_seconds: Quanto tempo o login dura (ex: 3600 segundos).
#
# [ESCREVA SUA FUNÇÃO AQUI]
