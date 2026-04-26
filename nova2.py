import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser
import os
import pyjokes
import requests
import sys
import subprocess

# Initialize engine globally
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 150)

def speak(audio):
    """Convert text to speech"""
    try:
        engine.say(audio)
        engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")

def wishMe():
    """Greet user based on time"""
    hours = int(datetime.datetime.now().hour)
    if hours >= 0 and hours < 12:
        speak("Good Morning!")
    elif hours >= 12 and hours < 15:
        speak("Good Afternoon!")
    elif hours >= 15 and hours <= 22:
        speak("Good Evening!")
    else:
        speak("Good Night!")
    speak("I am Nova. How can I help you?")

def takeCommand():
    """Take microphone input and return string output"""
    r = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Adjusting for ambient noise...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Listening....")
        r.pause_threshold = 0.8
        r.energy_threshold = 300
        
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
            return query.lower()
            
        except sr.WaitTimeoutError:
            print("Listening timed out...")
            return "none"
        except sr.UnknownValueError:
            print("Could not understand audio")
            return "none"
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return "none"

def takenote():
    """Save a note to file"""
    speak("What should I write?")
    note = takeCommand()
    
    if note != "none" and len(note) > 3:
        try:
            with open("notes.txt", "a") as file:
                file.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}: {note}\n")
            speak("Note taken successfully!")
        except Exception as e:
            print(f"Error saving note: {e}")
            speak("Sorry, I couldn't save the note")
    else:
        speak("I didn't catch that. Please try again.")

def readnote():
    """Read saved notes"""
    try:
        with open("notes.txt", "r") as file:
            notes = file.read()
        
        if notes.strip():
            speak("Here are your notes")
            print("\n" + "="*50)
            print(notes)
            print("="*50 + "\n")
            # Only speak first 500 characters to avoid long speech
            if len(notes) > 500:
                speak(notes[:500] + " and more. Check the console for full notes.")
            else:
                speak(notes)
        else:
            speak("You have no saved notes.")
    except FileNotFoundError:
        speak("You have no saved notes.")

def tellJoke():
    """Tell a random joke"""
    try:
        joke = pyjokes.get_joke()
        print(joke)
        speak(joke)
    except Exception as e:
        print(f"Joke error: {e}")
        speak("Why don't scientists trust atoms? Because they make up everything!")

def getWeather(city):
    """Get weather information for a city"""
    # Free API that doesn't require key (for testing)
    api_url = f"https://wttr.in/{city}?format=%C+%t+%w+%h"
    
    try:
        response = requests.get(api_url, timeout=10)
        
        if response.status_code == 200 and "Unknown" not in response.text:
            weather_info = response.text.strip()
            speak(f"The weather in {city} is {weather_info}")
            print(f"Weather: {weather_info}")
        else:
            speak(f"Sorry, I couldn't find weather information for {city}")
            
    except Exception as e:
        print(f"Weather error: {e}")
        speak("Sorry, I couldn't fetch the weather information. Please check your internet connection.")

def playMusic():
    """Play music from default music directory"""
    # Common music directories
    music_dirs = [
        os.path.expanduser("~/Music"),
        os.path.expanduser("~/Documents/Music"),
        "C:\\Users\\rohit\\Music",
        "D:\\Music",
        "C:\\Music"
    ]
    
    music_found = False
    for music_dir in music_dirs:
        if os.path.exists(music_dir):
            songs = [f for f in os.listdir(music_dir) if f.endswith(('.mp3', '.wav', '.m4a'))]
            if songs:
                song_path = os.path.join(music_dir, songs[0])
                try:
                    os.startfile(song_path)
                    speak(f"Playing {songs[0]}")
                    music_found = True
                    break
                except:
                    continue
    
    if not music_found:
        speak("No music files found. Please add music to your Music folder.")

def openWebsite(url, name):
    """Open a website"""
    try:
        webbrowser.open(url)
        speak(f"Opening {name}")
    except:
        speak(f"Sorry, couldn't open {name}")

def main():
    """Main execution loop with improved command matching"""
    wishMe()
    
    while True:
        query = takeCommand()
        
        if query == "none":
            continue
        
        print(f"Debug - Processing: {query}")
        
        # Wikipedia search
        if any(word in query for word in ['wikipedia', 'wiki']):
            speak('Searching Wikipedia...')
            search_term = query.replace('wikipedia', '').replace('wiki', '').strip()
            if search_term:
                try:
                    results = wikipedia.summary(search_term, sentences=2)
                    print(results)
                    speak(results)
                except:
                    speak("Sorry, I couldn't find that on Wikipedia")
            else:
                speak("What would you like to search on Wikipedia?")
        
        # Web browsing - IMPROVED MATCHING
        elif 'youtube' in query and ('open' in query or 'play' in query):
            openWebsite("https://youtube.com", "YouTube")
        
        elif 'google' in query and 'open' in query:
            openWebsite("https://google.com", "Google")
        
        elif 'stack overflow' in query:
            openWebsite("https://stackoverflow.com", "Stack Overflow")
        
        elif 'facebook' in query:
            openWebsite("https://facebook.com", "Facebook")
        
        elif 'github' in query:
            openWebsite("https://github.com", "GitHub")
        
        # Music - IMPROVED
        elif any(word in query for word in ['music', 'song', 'play music']):
            playMusic()
        
        # Time - IMPROVED
        elif any(word in query for word in ['time', 'current time', 'what time']):
            strTime = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {strTime}")
            print(f"Time: {strTime}")
        
        # Applications - IMPROVED
        elif any(word in query for word in ['vs code', 'visual studio code', 'open code']):
            vs_code_path = "C:\\Users\\rohit\\Downloads\\Code.exe"
            if os.path.exists(vs_code_path):
                try:
                    os.startfile(vs_code_path)
                    speak("Opening VS Code")
                except:
                    speak("Could not open VS Code")
            else:
                speak("VS Code not found at the specified location")
        
        elif 'calculator' in query:
            os.system('start calc')
            speak("Opening Calculator")
        
        elif 'notepad' in query:
            os.system('start notepad')
            speak("Opening Notepad")
        
        elif 'command prompt' in query or 'cmd' in query:
            os.system('start cmd')
            speak("Opening Command Prompt")
        
        # System commands
        elif 'shutdown' in query:
            speak("Shutting down in 10 seconds. Say 'cancel' to stop.")
            for i in range(10, 0, -1):
                print(f"Shutting down in {i}...")
                check = takeCommand()
                if 'cancel' in check:
                    speak("Shutdown cancelled")
                    break
            else:
                os.system("shutdown /s /t 1")
                break
        
        elif 'restart' in query:
            speak("Restarting the system")
            os.system("shutdown /r /t 5")
            break
        
        # Notes - IMPROVED
        elif any(word in query for word in ['take note', 'make a note', 'write note']):
            takenote()
        
        elif any(word in query for word in ['read note', 'read my notes', 'show notes']):
            readnote()
        
        # Jokes - IMPROVED
        elif any(word in query for word in ['joke', 'funny', 'tell me a joke']):
            tellJoke()
        
        # Weather - IMPROVED
        elif 'weather' in query:
            # Extract city name
            city = query.replace('weather', '').replace('in', '').replace('what is', '').replace('tell me', '').strip()
            if city and len(city) > 2:
                getWeather(city)
            else:
                speak("Please tell me the city name. For example, say 'weather in London'")
        
        # Search on Google
        elif 'search for' in query:
            search_term = query.replace('search for', '').strip()
            if search_term:
                webbrowser.open(f"https://www.google.com/search?q={search_term}")
                speak(f"Searching Google for {search_term}")
            else:
                speak("What would you like me to search?")
        
        # Open custom websites
        elif 'open' in query and ' website' in query:
            site = query.replace('open', '').replace('website', '').strip()
            if site:
                webbrowser.open(f"https://{site}.com")
                speak(f"Opening {site}")
        
        # Exit - IMPROVED
        elif any(word in query for word in ['stop', 'exit', 'quit', 'goodbye', 'bye']):
            speak("Thanks for talking. Have a nice day!")
            print("Goodbye!")
            break
        
        # Help
        elif 'help' in query or 'what can you do' in query:
            help_text = """I can help you with:
            - Wikipedia searches (say 'wikipedia Python')
            - Opening websites (say 'open YouTube')
            - Playing music (say 'play music')
            - Telling the time (say 'what time is it')
            - Opening apps (say 'open calculator')
            - Taking notes (say 'take note')
            - Reading notes (say 'read my notes')
            - Telling jokes (say 'tell me a joke')
            - Checking weather (say 'weather in London')
            - Searching Google (say 'search for cats')
            - System control (say 'shutdown' or 'restart')
            
            What would you like to do?"""
            speak(help_text)
            print(help_text)
        
        # Default response
        else:
            # Try to extract action if possible
            if 'open' in query:
                app = query.replace('open', '').strip()
                if app:
                    speak(f"I don't know how to open {app}. Try saying 'help' to see what I can do.")
                else:
                    speak("Say 'help' to see what I can do.")
            else:
                speak("Say 'help' to see what I can do.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGoodbye!")
    except Exception as e:
        print(f"Error: {e}")
        speak("Sorry, an error occurred. Please restart the program.")