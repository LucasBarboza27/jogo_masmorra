import random
import time

# Função para simular a probabilidade
def rolar_dado(lados=6):
    return random.randint(1, lados)

# Função para calcular a probabilidade de sucesso em uma ação
def calcular_probabilidade(probabilidade):
    return rolar_dado(100) <= probabilidade

# Função de escolha de ação
def escolher_acao():
    print("\nVocê está em uma sala da masmorra.")
    print("Escolha uma ação:")
    print("1. Atravessar pela ponte segura (Risco Baixo - 90% de chance de sucesso)")
    print("2. Pegar o atalho pela caverna escura (Risco Alto - 20% de chance de sucesso, mas grande recompensa)")
    
    escolha = input("Escolha 1 ou 2: ")
    
    if escolha == "1":
        return "baixo"
    elif escolha == "2":
        return "alto"
    else:
        print("Escolha inválida. Tente novamente.")
        return escolher_acao()

# Função para resolver a ação do jogador
def resolver_acao(tipo_acao):
    if tipo_acao == "baixo":
        print("\nVocê escolheu atravessar pela ponte segura.")
        sucesso = calcular_probabilidade(90)  # 90% de chance de sucesso
        if sucesso:
            print("Você atravessou a ponte com sucesso e avançou 1 sala!")
            return 1
        else:
            print("Você caiu da ponte e voltou ao início!")
            return -1
    elif tipo_acao == "alto":
        print("\nVocê escolheu pegar o atalho pela caverna escura.")
        sucesso = calcular_probabilidade(20)  # 20% de chance de sucesso
        if sucesso:
            print("Você escapou com sucesso e avançou 5 salas!")
            return 5
        else:
            print("Você se perdeu na caverna e voltou ao início!")
            return -5

# Função principal do jogo
def jogar():
    print("Bem-vindo ao jogo 'Aventura na Masmorra'!")
    time.sleep(1)
    
    pontos = 0
    salas = 0
    while True:
        print(f"\nVocê está na sala {salas+1}. Pontos atuais: {pontos}")
        tipo_acao = escolher_acao()
        resultado = resolver_acao(tipo_acao)
        pontos += resultado
        salas += 1

        if pontos < 0:
            print("\nVocê perdeu! Você não conseguiu sobreviver à masmorra.")
            break
        elif salas == 10:
            print("\nVocê alcançou o final da masmorra com sucesso!")
            break
        else:
            continuar = input("\nDeseja continuar? (s/n): ")
            if continuar.lower() != "s":
                break
    
    print(f"\nFim de jogo! Você avançou {salas} salas e obteve {pontos} pontos.")
    if pontos >= 10:
        print("Parabéns, você foi vitorioso!")
    else:
        print("Infelizmente, você não conseguiu completar a aventura.")

# Iniciar o jogo
if __name__ == "__main__":
    jogar()
