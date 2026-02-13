import time
from voz import falar, ouvir
from logica import gerar_pergunta


def jogar():
    language = 'pt'
    pergunta, resposta_correta = gerar_pergunta()
    falar(pergunta, language)
    
    inicio = time.time() # Começa a contar o tempo
    resposta_usuario = ouvir(language)
    fim = time.time()
    
    tempo_decorrido = fim - inicio
    limite = 10 # segundos
    
    if tempo_decorrido > limite:
        falar("Tempo esgotado! Você demorou demais.", language)
    elif resposta_usuario == resposta_correta:
        falar(f"Correto! Você levou {int(tempo_decorrido)} segundos.",language)
    else:
        falar(f"Errou! A resposta era {resposta_correta}.", language)

jogar()
