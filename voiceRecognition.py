import speech_recognition as sr
import pyttsx3
import webbrowser
import time


recognizer = sr.Recognizer()
engine = pyttsx3.init()


try:
    voices = engine.getProperty('voices')
   
    engine.setProperty('voice', voices[0].id) 
except Exception as e:
    print(f"Advertencia: No se pudo configurar la voz en español. {e}")

def speak(text):
   
    print(f"Asistente: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    
    with sr.Microphone() as source:
        
        recognizer.adjust_for_ambient_noise(source, duration=1.0) 
        print("🟢 Escuchando")
        
        try:
           
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("Tiempo de espera agotado. No se detectó ningún comando.")
            return ""

    try:
        command = recognizer.recognize_google(audio, language='es-ES').lower()
        print(f"Tu dijiste: {command}")
        return command
    except sr.UnknownValueError:
        print("🔴 No se pudo entender el audio.")
        return ""
    except sr.RequestError:
        speak("Lo siento, no puedo acceder al servicio de reconocimiento de voz. Verifica tu conexión a Internet.")
        return ""
        
def run_assistant():
    
    speak("Hola Alexis, estoy lista para servirte. Dime el comando de voz")
    
    command = listen()
    
    if "amazon" in command:
        speak("¿Qué artículo quieres que busque en Amazon?")
        search_term = listen()
        if search_term:
            webbrowser.open(f"https://www.amazon.es/s?k={search_term}")
            speak(f"Buscando {search_term} en Amazon.")
            
    elif "busca en google" in command:
        speak("¿Qué quieres que busque en Google?")
        search_term = listen()
        if search_term:
            webbrowser.open(f"https://www.google.com/search?q={search_term}")
            speak(f"Buscando {search_term} en Google.")
            
    elif "youtube" in command:
        speak("¿Qué video o canal quieres ver en YouTube?")
        search_term = listen()
        if search_term:
            webbrowser.open(f"https://www.youtube.com/results?search_query={search_term}")
            speak(f"Abriendo YouTube y buscando {search_term}.")

    elif "hora" in command:
        current_time = time.strftime("%H horas y %M minutos")
        speak(f"Son las {current_time}")

    elif command:
        speak("Lo siento, ese comando no está programado. Intenta con 'Amazon' o 'Busca en Google'.")
        
    speak("Terminando sesión. ¡Hasta pronto!")

if __name__ == "__main__":
    run_assistant()