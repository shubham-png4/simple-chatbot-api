import speech_recognition as sr
import pyttsx3
import pyautogui
import os
import sys

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)  # Speaking speed

def speak(text):
    """Convert text to voice output."""
    print(f"JARVIS: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    """Capture audio input from the microphone."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5)
            command = recognizer.recognize_google(audio)
            print(f"You: {command}")
            return command.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            speak("Speech recognition service is offline.")
            return ""
        except sr.WaitTimeoutError:
            return ""

def execute_command(command):
    """Map voice commands to safe system actions."""
    if not command:
        return

    # Desktop Navigation & Shortcuts
    if "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad" if os.name == "nt" else "open -a TextEdit")

    elif "take screenshot" in command:
        screenshot = pyautogui.screenshot()
        screenshot.save("screenshot.png")
        speak("Screenshot saved to current folder")

    elif "volume up" in command:
        pyautogui.press("volumeup")
        speak("Increasing volume")

    elif "volume down" in command:
        pyautogui.press("volumedown")
        speak("Decreasing volume")

    # Safe System Operations
    elif "lock system" in command:
        speak("Locking system")
        if os.name == "nt":
            os.system("rundll32.exe user32.dll,LockWorkStation")
        else:
            os.system("pmset displaysleepnow")

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        sys.exit()

    else:
        speak("Command not recognized or allowed.")

# Main Execution Loop
if __name__ == "__main__":
    speak("JARVIS system initialized. How can I help you?")
    while True:
        user_command = listen()
        if user_command:
            execute_command(user_command)