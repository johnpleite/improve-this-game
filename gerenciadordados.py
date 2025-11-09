import json
import os

class GerenciadorDados:
    def __init__(self):
        f = open("dados.json", "x")

    def salvarplayer(personagem):
        personagem.dados = {
            "nome": personagem.nome,
            "vidamax": personagem.vidamax,
            "vida": personagem.vida,
            "nivel": personagem.nivel,
            "xp": personagem.xp
        }
        with open("dados.json", "w") as f:
            json.dump(personagem.dados, f)

    def carregarplayer():
        if os.path.exists("dados.json"):
            try:
                with open("dados.json", "r") as f:
                    dados = json.load(f)
                    return dados
            except json.JSONDecodeError:
                return {}
            return {}
    