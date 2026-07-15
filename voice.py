import pyttsx3 as voice

engine = voice.init()  
engine.setProperty("rate", 150)
engine.setProperty("volume", 0.9)
engine.say("Hello, I am speaking using pyttsx3!")
engine.runAndWait()
