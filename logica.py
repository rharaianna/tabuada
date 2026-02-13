import random

def gerar_pergunta():
    num1 = random.randint(1, 10)
    num2 = random.randint(1, 10)

    pergunta = f"Quanto é {num1} vezes {num2}?"
    resposta_correta = str(num1 * num2)
    
    return pergunta, resposta_correta
