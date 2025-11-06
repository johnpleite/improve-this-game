from personagem import ListaPersonagens
# Criando personagens e vilões
heroi = ListaPersonagens.link
npc = ListaPersonagens.zelda
vilao = ListaPersonagens.ganon

class main():
    def batalha(player, inimigo):
        while True:
            if player.vida <= 0 or inimigo.vida <= 0:
                break
            print('')
            print(player)
            print(inimigo)
            print('')
            print("[1] Atacar")
            opcao = input("Escolha sua opção: ")

            if opcao == '1':
                player.ataque(inimigo, player.atk)
            
            inimigo.escolheracao(player)

if __name__ == "__main__":
    main.batalha(heroi, vilao)
