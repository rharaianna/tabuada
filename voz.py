import whisper
from gtts import  gTTS
import os
import pygame
import speech_recognition as sr

pygame.mixer.init()
model = whisper.load_model("small")

def falar(texto,language):
    gtts_object = gTTS(text=texto, lang=language, slow=False)
    response_audio = "response_audio.mp3"
    gtts_object.save(response_audio)
    
    pygame.mixer.music.load(response_audio)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy(): # Espera o áudio acabar
        continue
    
    pygame.mixer.music.unload() # Libera o arquivo
    os.remove(response_audio)


def ouvir(language):
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Pode falar...")
        # Ajusta para o ruído ambiente
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio_data = r.listen(source)

        with open("input_audio.wav", "wb") as f:
            f.write(audio_data.get_wav_data())


    result = model.transcribe("input_audio.wav", fp16=False, language=language)
    
    transcription = result["text"].strip().lower()
    transcription = transcription.replace(".", "").replace(",", "")
    
    print(f"Você disse: {transcription}")
    return transcription
