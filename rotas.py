from flask import Blueprint, jsonify, request
from consultas import consultas

rotas = Blueprint("rotas", __name__)

#Rota para ver todas a consultas
@rotas.route('/consultas', methods=['GET'])
def ver_consultas():

    return jsonify(consultas)

#Rota para visualizar cada consulta por ID
@rotas.route('/consultas/<int:id>', methods=['GET'])
def visualizar_consultas(id):

    #Vai ser percorrido o ID que foi informado.
    for consulta in consultas:

        if consulta.get('id') == id:

            return jsonify(consulta)
        
    return jsonify({'erro': 'Consulta não encontrada.'}),404

#Rota para editar algum dado da consulta, através do ID.
@rotas.route('/consultas/<int:id>', methods=['PUT'])
def editar_consultas(id):
    
    alterar_consultas = request.get_json()

    for indice, consulta in enumerate(consultas):

        if consulta.get('id') == id:

            consultas[indice].update(alterar_consultas)

            return jsonify(consultas[indice])
        

#Rota para criar nova consulta.        
@rotas.route('/consultas', methods=["POST"])
def consulta_nova():

    consultas_novas = request.get_json()

    consultas.append(consultas_novas)

    return jsonify(consultas)


#Rota para deletar alguma consulta.
@rotas.route('/consultas/<int:id>', methods=['DELETE'])
def excluir_id_consultas(id):

    for indice,excluir in enumerate(consultas):

        if excluir.get('id') == id:

            del consultas[indice]

            return jsonify(consultas)