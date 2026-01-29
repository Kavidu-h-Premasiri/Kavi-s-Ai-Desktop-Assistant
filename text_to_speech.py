import pyttsx3 #ape text eka speech ekak krnn puluwn

def text_to_speech(text):
    engine = pyttsx3.init() 
    rate = engine.getProperty('rate') #text eka speech ekk krnn yana speed eka
    engine.setProperty('rate',rate-70)
    engine.say(text)
    engine.runAndWait() #next voice input eka enakam waiting time ekak thiyn innw

#text_to_speech("Welcome to Kavi's Ai Desktop Assistant")  hardcode krl thiyenne one voice eka
