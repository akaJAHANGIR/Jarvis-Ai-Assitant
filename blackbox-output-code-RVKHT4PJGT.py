import speech_recognition as sr
import pyttsx3
import openai
from datetime import datetime

# Set up OpenAI API (replace with your key)
openai.api_key = 'your-api-key-here'

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 180)  # Speed of speech

def speak(text):
    """Convert text to speech."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Listen for voice input and return transcribed text."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for command...")
        recognizer.adjust_for_ambient_noise(source)  # Reduce background noise
        audio = recognizer.listen(source)
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't understand that. Please try again.")
            return None
        except sr.RequestError:
            speak("Speech recognition service is unavailable.")
            return None

def process_command(command):
    """Process the voice command."""
    if "hello" in command or "hi" in command:
        speak("Hello! How can I assist you today?")
    elif "time" in command:
        current_time = datetime.now().strftime("%H:%M")
        speak(f"The current time is {current_time}.")
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        return False  # Signal to exit the loop
    else:
        # Use AI for general queries
        try:
            response = openai.Completion.create(
                engine="text-davinci-003",  # Or use "gpt-3.5-turbo" for chat
                prompt=f"Respond helpfully to this command: {command}",
                max_tokens=100,
                temperature=0.7
            )
            ai_response = response.choices[0].text.strip()
            speak(ai_response)
        except Exception as e:
            speak("I'm having trouble connecting to the AI service. Please check your internet or API key.")
            print(f"Error: {e}")
    return True  # Continue the loop

# Main loop
speak("Voice assistant activated. Say 'exit' to stop.")
while True:
    command = listen()
    if command:
        if not process_command(command):
            break