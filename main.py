from time import sleep
import random
import os
import platform

class Game:

    def __init__(self):
        self.tamanho = 1
        self.tempo_atual = 3
        self.pontuacao = 0
        self.numero_atual = None
        self.jogo_ativo = True
        self.numero_tentativas = 0

    def limpar_tela(self):
        if platform.system == "Windows":
            os.system("cls")
        else:
            os.system("clear")

    def apresentar_jogo(self):
        msg = """
            Bem vindo ao Memorizando!

            Neste jogo serão apresentados números aleatórios
            e conforme você for acertando, eles irão aumentado
            de tamanho e você terá um pouco mais de tempo para
            memorizar. Caso erre, será gerado um novo número
            aleatório e você terá um pouco mais de tempo para
            memorizar também.
            """
        
        print(msg)
    
    def gerar_numero_aleatorio(self) -> int:
        if self.tamanho < 1:
            print("Erro de tamanho")
        
        inferior = 10 ** (self.tamanho - 1)
        superior = (10 ** self.tamanho) - 1

        return random.randint(inferior, superior)
    
    def passar_de_nivel(self):
        self.tamanho += 1
        self.pontuacao += 1
        self.tempo_atual = 1.1 * self.tempo_atual
        return self.tamanho
    
    def continuar(self) -> bool:

        while True:
            opcao = input("Deseja continuar?(s/n)").lower()

            if opcao == "s":
                print("Continuando...")
                return True
            elif opcao == "n":
                print(f"Finalizando com {self.pontuacao} pontos!")
                return False
            else:
                print("Você digitou algo errado!")
        
    
    def errou_numero(self):
        self.tempo_atual = 1.2 * self.tempo_atual
    
    def mostrar_numero_na_tela(self):
        self.numero_atual = self.gerar_numero_aleatorio()
        print("=" * 50)
        print()
        print(self.numero_atual)
        print()
        print("=" * 50)
        sleep(self.tempo_atual)
        self.limpar_tela()

    def checar_valor(self):
        self.numero_tentativas += 1
        
        try:
            valor = int(input("Digite o valor que você memorizou: "))

            if valor == self.numero_atual:
                self.passar_de_nivel()
            else:
                print(f"Você digitou {valor}, mas deveria ter digitado {self.numero_atual}")
                self.errou_numero()
        except ValueError:
            print("Você digitou algo errado!")
        


    def rodar(self):
        self.apresentar_jogo()
        while self.jogo_ativo:
            self.mostrar_numero_na_tela()
            self.checar_valor()

            if not self.continuar():
                self.jogo_ativo = False



if __name__ == "__main__":
    jogo = Game()
    jogo.rodar()
    
