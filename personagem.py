from random import randint
from rich.console import Console
from gerenciadordados import GerenciadorDados

console = Console()
class Personagem:
    """
    A classe Personagem representa um personagem genérico em um jogo.
    """
    def __init__(self, nome, vidamax):
        self.nome = nome
        self.vidamax = vidamax
        self.vida = vidamax
        self.nivel = 1
        self.xp = 0
        # atributos
        self.atk = 0
        self.defs = 0
        self.luk = 0

    def alterar_vida(self, incremento):
        """
        Altera a vida do personagem por um número positivo ou negativo
        """
        if incremento >= 0:
            self.vida += incremento
        else:
            if self.vida < incremento:
                self.vida = 0
            else:
                self.vida += incremento

    def update_nome(self, nome_editado):
        """
        Atualiza o nome do personagem.
        """
        self.nome = nome_editado

    def __str__(self):
        return f'Personagem: {self.nome}, Idade: {self.idade}, Vida: {self.vida}'
    
    def ataque(self, alvo, dano):
        """
        Reduz a vida de outro personagem atacado pelo vilão.
        """
        console.print(f'{self.nome} atacou {alvo.nome} por {dano} dano!')
        dano = dano * -1
        alvo.alterar_vida(dano)

    def alterar_xp(self, incremento):
        """
        Altera seu XP e aumenta seu nível após ganhar 100 xp.
        """
        self.xp += incremento
        print(f'{self.nome} ganhou {self.xp} pontos de experiencia!')
        if self.xp > 100:
            while self.xp >= 100:
                self.xp -= 100
                self.nivel += 1
                print(f'{self.nome} aumentou para o nível {self.nivel}!')

class Heroi(Personagem):
    """
    A classe Heroi representa as características de um heroi no jogo.
    Herda da classe Personagem.
    """
    def __init__(self, nome, vidamax, vida, nivel, xp):
        super().__init__(nome, vidamax)
        self.nivel = nivel
        self.atk = 5 * (1 + (self.nivel / 2) )
        self.defs = 2 * (1 + (self.nivel / 3))
        self.luk = 1 * (1 + (self.nivel / 4))

    def __str__(self):
        return f'{self.nome}\n{self.vida}/{self.vidamax}\nNível: {self.nivel}'

class Vilao(Personagem):
    """
    A classe Vilao representa as características de um vilão no jogo.
    Herda da classe Personagem.
    """
    def __init__(self, nome, vidamax, atk, defs, luk, exp):
        super().__init__(nome, vidamax)
        # Definir atributos do vilão, incluindo quanto XP ele dá ao jogador após ser derrotado.
        self.atk = atk
        self.defs = defs
        self.luk = luk
        self.exp = exp

    def __str__(self):
        return f'{self.nome}\n{self.vida}/{self.vidamax}'
    
    def escolheracao(self, alvo):
        escolha = randint(0, 10)
        if escolha < 5:
            self.ataque(alvo, 10)

class GerenciadorPlayer:
        def criarpersonagem(nome, vida, nivel):
            heroi = Heroi(nome, vida, vida, nivel, 0)
            GerenciadorDados.salvarplayer(heroi)

class ListaNPCS:
    zelda = Personagem('Zelda', 80)
    ganon = Vilao('Ganon', 120, 10, 5, 5, 300)