import pyttsx3
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


if __name__=='__main__':
    print("welcome back to robospeaker 1.1 create by Anuj")
    while True:
        x=input("enter what you want to  speak:")
        if x.lower()=="exit":
            print("goodbye")
            speak ("goodbye")
            break
            break
        try:
            speak(x)

        except Exception as e:
            print("error",e)