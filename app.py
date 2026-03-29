from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
ARQUIVO_JSON = 'alunos.json'

# Função auxiliar para ler os dados do arquivo JSON
def ler_dados():
    if not os.path.exists(ARQUIVO_JSON):
        return []
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

# Função auxiliar para salvar os dados no arquivo JSON
def salvar_dados(dados):
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)

# 1. CREATE (Cadastrar um novo aluno) - POST
@app.route('/alunos', methods=['POST'])
def cadastrar_aluno():
    dados_recebidos = request.get_json()
    alunos = ler_dados()
    
    # Gera um ID simples baseado no tamanho da lista
    novo_id = 1 if len(alunos) == 0 else alunos[-1]['id'] + 1
    
    novo_aluno = {
        "id": novo_id,
        "nome": dados_recebidos.get("nome"),
        "curso": dados_recebidos.get("curso")
    }
    
    alunos.append(novo_aluno)
    salvar_dados(alunos)
    
    return jsonify(novo_aluno), 201

# 2. READ (Listar todos os alunos) - GET
@app.route('/alunos', methods=['GET'])
def listar_alunos():
    alunos = ler_dados()
    return jsonify(alunos), 200

# 3. UPDATE (Atualizar um aluno existente) - PUT
@app.route('/alunos/<int:id_aluno>', methods=['PUT'])
def atualizar_aluno(id_aluno):
    dados_recebidos = request.get_json()
    alunos = ler_dados()
    
    for aluno in alunos:
        if aluno['id'] == id_aluno:
            aluno['nome'] = dados_recebidos.get("nome", aluno['nome'])
            aluno['curso'] = dados_recebidos.get("curso", aluno['curso'])
            salvar_dados(alunos)
            return jsonify(aluno), 200
            
    return jsonify({"erro": "Aluno não encontrado"}), 404

# 4. DELETE (Excluir um aluno) - DELETE
@app.route('/alunos/<int:id_aluno>', methods=['DELETE'])
def deletar_aluno(id_aluno):
    alunos = ler_dados()
    
    alunos_filtrados = [aluno for aluno in alunos if aluno['id'] != id_aluno]
    
    if len(alunos) == len(alunos_filtrados):
        return jsonify({"erro": "Aluno não encontrado"}), 404
        
    salvar_dados(alunos_filtrados)
    return jsonify({"mensagem": "Aluno removido com sucesso"}), 200

if __name__ == '__main__':
    app.run(debug=True)