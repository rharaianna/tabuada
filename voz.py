from gtts import  gTTS
import whisper
from IPython.display import Audio, display


model = whisper.load_model("small")

def falar(texto,language):
    gtts_object = gTTS(text=texto, lang=language, slow=False)
    # Salva o áudio da resposta no arquivo especificado (pasta padrão do Google Colab)
    response_audio = "response_audio.wav"
    gtts_object.save(response_audio)
    # Reproduz o áudio da resposta salvo no arquivo
    display(Audio(response_audio, autoplay=True))


def ouvir(record_file,language):
    result = model.transcribe(record_file, fp16=False, language=language)
    transcription = result["text"].strip().lower()

    transcription = transcription.replace(".", "").replace(",", "")
    
    print(f"Você disse: {transcription}")
    return transcription
