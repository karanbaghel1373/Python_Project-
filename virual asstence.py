import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import os


recognizer = sr.Recognizer()
recognizer = energy_threshold = 300
recognizer = dynamic_energy_threshold = True


chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe %s"
chrome = webbrowser.get(chrome_path)



def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    
    

def processcommand(c):
    print("Command:", c)
    if "open google" in c.lower():
        chrome.open("https://google.com")

    elif "open youtube" in c.lower():
        chrome.open("https://youtube.com")

    elif "open aws" in c.lower():
        chrome.open("https://eu-north-1.signin.aws.amazon.com/oauth?client_id=arn%3Aaws%3Asignin%3A%3A%3Aconsole%2Fcanvas&code_challenge=MkAmqQrdV052sNsLoaRpSa99kHPtSIex8YbZe2hcBdw&code_challenge_method=SHA-256&response_type=code&redirect_uri=https%3A%2F%2Feu-north-1.console.aws.amazon.com%2Fconsole%2Fhome%3Fca-oauth-flow-id%3D7208%26hashArgs%3D%2523%26isauthcode%3Dtrue%26nc2%3Dh_si%26region%3Deu-north-1%26src%3Dheader-signin%26state%3DhashArgsFromTB_eu-north-1_2ead11a23fa94502")

    elif "open classroom" in c.lower():
        chrome.open("https://classroom.google.com/")

    elif "open chat" in c.lower():
        chrome.open("https://chatgpt.com/")

    elif "open my resume" in c.lower():
        chrome.open("https://karanbaghel.s3.eu-north-1.amazonaws.com/Karan+Baghel+-+CV+.pdf")

    elif "internal assignment" in c.lower():
        chrome.open("https://pragyan.oldcdu.ac.in/dashboard")

    elif c.lower().startswith("play"):
        songs = " ".join(c.lower().split()[1:])

        if songs in musiclibrary.music:
            link = musiclibrary.music[songs]
            chrome.open(link)

    
        else:
            speak("Song nahi mila, dobara bolo")
    elif "notepad" in c.lower():
        os.system("notepad")

    elif "open whatsapp" in c.lower():
        chrome.open("https://web.whatsapp.com")

   
    elif "open AI" in c.lower():
        chrome.open("https://claude.ai/")

    elif "shutdown computer" in c.lower():
        os.system("shutdown /s /t 5")

    elif "close chrome" in  c.lower():
        os.system("taskkill /f /im chrome.exe")
        speak("chrome closed")

    elif "open MYSQL" in c.lower():
        os.system("start MYSQL")
    elif "open workbench" in c.lower():
        os.system(r"")
       
    else:
        speak("Command not found")

if __name__ == "__main__":
    speak("Initializing... Baghel Saab Assistant")

    while True:
        print("Recognizing...")
        try:
            with sr.Microphone(device_index=1) as source:
                print("Listening...")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

            lines = recognizer.recognize_google(audio)
            print("You said:", lines)

            if "radhe radhe" in lines.lower():
                speak("Yes sir, kaise how can help you")

            
                
                try:
                    with sr.Microphone(device_index=1) as source:
                        print("Haan ji sir, bolo...")
                        recognizer.adjust_for_ambient_noise(source, duration=1)
                        audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)

                   

                    command = recognizer.recognize_google(audio),language = "en - IN"

                    print("Command suna gaya:", command)


                    if "stop" in command:           # <-- STOP word
                        speak("Theek hai sir, so raha hoon.")
                        print("Active Mode OFF")
                        break  
                    processcommand(command)

                    

                except sr.UnknownValueError:
                    print("Speech samajh nahi aayi")
                    speak("Samajh nahi aaya")

                except sr.WaitTimeoutError:
                    print("Timeout hua")
                    speak("Koi awaaz nahi aayi")
                except Exception as e:
                    print("Command error:", e)

        except sr.UnknownValueError:
            pass
        except sr.WaitTimeoutError:
            print("Timeout — sun raha hoon...")
        except Exception as e:
            print("Error:", e)