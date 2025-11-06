from random import randint
class Personagem:
    """
    A classe Personagem representa um personagem genérico em um jogo.
    """
    def __init__(self, nome, idade, vidamax):
        self.nome = nome
        self.idade = idade
        self.vidamax = vidamax
        self.vida = vidamax

    def alterar_vida(self, incremento):
        """
        Altera a vida do personagem por um número positivo ou negativo
        """
        if incremento >= 0:
            self.vida += incremento
            print(f'Vida de {self.nome} após upgrade: {self.vida}')
        else:
            if self.vida < incremento:
                self.vida = 0
            else:
                self.vida += incremento
            print(f'Vida de {self.nome} após downgrade: {self.vida}')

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
        print(f'{self.nome} atacou {alvo.nome} por {dano} dano!')
        dano = dano * -1
        alvo.alterar_vida(dano)
    
class Heroi(Personagem):
    """
    A classe Heroi representa as características de um heroi no jogo.
    Herda da classe Personagem.
    """
    def __init__(self, nome, idade, vidamax, nivel):
        super().__init__(nome, idade, vidamax)
        self.nivel = nivel
        self.xp = 0
        self.atk = 5 * 1 + (self.nivel / 2) 

    def alterar_xp(self, incremento):
        self.xp += incremento
        print(f'{self.nome} ganhou {self.xp} pontos de experiencia!')
        if self.xp > 100:
            while self.xp >= 100:
                self.xp -= 100
                self.nivel += 1
                print(f'{self.nome} aumentou para o nível {self.nivel}!')

    def __str__(self):
        return f'Herói: {self.nome}, Idade: {self.idade}, Vida: {self.vida}, Nível: {self.nivel}'

class Vilao(Personagem):
    """
    A classe Vilao representa as características de um vilão no jogo.
    Herda da classe Personagem.
    """
    def __init__(self, nome, idade, vidamax, maldade):
        super().__init__(nome, idade, vidamax)
        niveis_validos = ['Baixa', 'Média', 'Alta']
        if maldade not in niveis_validos:
            raise ValueError(f"Nível de maldade inválido! Escolha entre {niveis_validos}")
        self.maldade = maldade

    def __str__(self):
        return f'Vilão: {self.nome}, Idade: {self.idade}, Vida: {self.vida}, Maldade: {self.maldade}'
    
    def escolheracao(self, alvo):
        escolha = randint(0, 10)
        if escolha < 5:
            self.ataque(alvo, 10)

class ListaPersonagens:
    link = Heroi('Link', 30, 100, 1)
    zelda = Personagem('Zelda', 28, 80)
    ganon = Vilao('Ganon', 45, 120, 'Alta')