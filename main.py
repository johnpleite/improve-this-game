from personagem import ListaNPCS, Heroi, GerenciadorPlayer
from rich.console import Console
from rich.panel import Panel
from rich.columns import Columns
from gerenciadordados import GerenciadorDados
console = Console()

heroi = Heroi(**GerenciadorDados.carregarplayer())
npc = ListaNPCS.zelda
vilao = ListaNPCS.ganon

class main:
    def main():
        console.clear()
        while True:
            console.print("[1] Gerenciar Personagem")
            console.print("[2] Procurar Inimigos")
            opcao = input("Escolha sua opção: ")
            console.clear()

            if opcao == '1':
                main.gerenciarpersonagem()

            if opcao == '2':
                main.batalha(heroi, vilao)

    def gerenciarpersonagem():
        console.clear()
        while True:
            console.print("[1] Criar/Editar Personagem")
            console.print("[0] Retornar Menu")
            opcao = input("Escolha sua opção: ")
            console.clear()

            if opcao == '1':
                nome = input("Escolha o nome do seu personagem: ")
                GerenciadorPlayer.criarpersonagem(nome, 100, 1)
                
            if opcao == '0':
                return

    def batalha(player, inimigo):
        console.clear()
        while True:
            if player.vida <= 0:
                console.print("Você foi derrotado.")
                return
            if inimigo.vida <= 0:
                console.print("Você ganhou!")
                return
            personagens = [Panel(f'{player}'), Panel(f'{inimigo}')]
            colunapersonagens = Columns(personagens)
            console.print(colunapersonagens)
            console.print("[1] Atacar \n[2] Correr")
            opcao = input("Escolha sua opção: ")
            console.clear()

            if opcao == '1':
                player.ataque(inimigo, player.atk)
            if opcao == '2':
                return
            
            inimigo.escolheracao(player)

if __name__ == "__main__":
    main.main()