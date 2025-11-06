from personagem import ListaPersonagens
from rich.console import Console, Group
from rich.panel import Panel
from rich.columns import Columns
console = Console()

# Criando personagens e vilões
heroi = ListaPersonagens.link
npc = ListaPersonagens.zelda
vilao = ListaPersonagens.ganon

class main():
    # TODO: sistema de defender, de itens, habilidades e dialogo
    # criar personagens, salvar personagens, adicionar mais inimigos
    # adicionar sistema de registros de ação
    def batalha(player, inimigo):
        console.clear()
        while True:
            if player.vida <= 0 or inimigo.vida <= 0:
                break
            personagens = [Panel(f'{player}'), Panel(f'{inimigo}')]
            colunapersonagens = Columns(personagens)
            console.print(colunapersonagens)
            console.print("[1] Atacar \n[2] Defender")
            opcao = input("Escolha sua opção: ")
            console.clear()

            if opcao == '1':
                player.ataque(inimigo, player.atk)
            
            inimigo.escolheracao(player)

if __name__ == "__main__":
    main.batalha(heroi, vilao)
