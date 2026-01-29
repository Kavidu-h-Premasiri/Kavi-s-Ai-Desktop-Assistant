import speech_recognition as sr  #speech_recognition(meka library ekak) kiyn eka issrht use krnne ser kiyl

def speech_to_text():
    r = sr.Recognizer()  #api input krn audio eka r kiyn ekt danawa
    with sr.Microphone() as source:   #microphone eken ganna audio source eka source kiyn ekt assign krnw
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source) #microphone eken dena audio eka recognize krgena audio kiyn variable ekt dnw

        try:
            voice_data = r.recognize_google(audio)
            print(voice_data)
            return voice_data.lower()   # ✅ ALWAYS return string

        except sr.UnknownValueError:
            print("error")
            return ""                  # ✅ return empty string

        except sr.RequestError:
            print("Request error")
            return ""

# speech_to_text()
