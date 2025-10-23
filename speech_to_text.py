import speech_recognition as sr

# Initialize the recognizer
recognizer = sr.Recognizer()


with sr.Microphone() as source:
    print("🎤 Speak something... (I'll start listening now)")
    recognizer.adjust_for_ambient_noise(source)  # reduce background noise
    audio = recognizer.listen(source)

try:
    # Convert speech to text
    text = recognizer.recognize_google(audio)
    print("\n📝 You said:")
    print(text)

except sr.UnknownValueError:
    print("❌ Sorry, I couldn't understand the audio.")
except sr.RequestError:
    print("⚠️ Could not connect to Google Speech Recognition service.")
