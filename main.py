# Our main file.

import speech_recognition as sr

# cria um reconhecedor 
r = sr.Recognizer()

# Abrir microphone para capturar
with sr.Microphone() as source:
    audio = r.listen(source) # Define microfone como fonte de audio
    print(r.recognize_google(audio))
    