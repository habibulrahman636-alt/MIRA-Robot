import cv2
import serial
import time
import speech_recognition as sr
import threading
import asyncio
import edge_tts
import pygame
import os
import tempfile
from groq import Groq

# ===== KONFIGURASI =====
ARDUINO_PORT = 'COM6'
GROQ_API_KEY = "ISI_API_KEY_GROQ_KAMU_DI_SINI"
HAAR_PATH = r'C:\Users\habibul rahman\AppData\Local\Programs\Python\Python313\Lib\site-packages\cv2\data\haarcascade_frontalface_default.xml'

# Suara edge-tts yang natural
# Indonesia: id-ID-ArdiNeural (pria) atau id-ID-GadisNeural (wanita)
# English: en-US-GuyNeural (pria natural) atau en-US-JennyNeural (wanita)
VOICE_ID = "en-US-GuyNeural"
VOICE_ID_ID = "id-ID-ArdiNeural"

# ===== SETUP =====
arduino = serial.Serial(ARDUINO_PORT, 9600, timeout=1)
time.sleep(2)

client = Groq(api_key=GROQ_API_KEY)
recognizer = sr.Recognizer()
mic = sr.Microphone()
face_cascade = cv2.CascadeClassifier(HAAR_PATH)
cap = cv2.VideoCapture(0)

pygame.mixer.init()

current_mood = ""
is_talking = False
prev_face_detected = False
ping_timer = time.time()
last_language = "id"

# ===== FUNGSI MOOD =====
def set_mood(mood):
    global current_mood
    if mood != current_mood:
        current_mood = mood
        if mood == "happy":       arduino.write(b'H')
        elif mood == "cool":      arduino.write(b'C')
        elif mood == "sad":       arduino.write(b'S')
        elif mood == "surprised": arduino.write(b'X')

# ===== TEXT TO SPEECH (NATURAL) =====
async def speak_async(text, lang="id"):
    voice = VOICE_ID_ID if lang == "id" else VOICE_ID
    
    # Simpan audio ke file temp
    tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tmp_path = tmp_file.name
    tmp_file.close()

    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(tmp_path)

    # Play audio
    pygame.mixer.music.load(tmp_path)
    pygame.mixer.music.play()
    
    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)
    
    pygame.mixer.music.unload()
    os.unlink(tmp_path)

def speak(text, lang="id"):
    global is_talking
    is_talking = True
    set_mood("happy")
    asyncio.run(speak_async(text, lang))
    is_talking = False

# ===== DETEKSI BAHASA SEDERHANA =====
def detect_language(text):
    indonesian_words = ["apa", "siapa", "dimana", "kapan", "bagaimana", 
                       "kenapa", "kamu", "saya", "aku", "halo", "hai",
                       "tolong", "terima", "kasih", "ya", "tidak", "bisa",
                       "mau", "yang", "dan", "atau", "ini", "itu"]
    text_lower = text.lower()
    for word in indonesian_words:
        if word in text_lower.split():
            return "id"
    return "en"

# ===== AI RESPONSE =====
def ask_mira(user_input, lang="id"):
    if lang == "id":
        system_prompt = """Kamu adalah MIRA, asisten AI yang cerdas, natural, dan membantu. 
        Jawab dalam Bahasa Indonesia yang natural dan sopan.
        Jadilah seperti asisten pribadi yang profesional — seperti Jarvis tapi berbahasa Indonesia.
        Jawaban singkat dan padat, maksimal 2-3 kalimat.
        Jangan gunakan emoji atau simbol aneh dalam jawaban."""
    else:
        system_prompt = """You are MIRA, an intelligent and natural AI assistant.
        Answer in natural, professional English.
        Be like a personal assistant — smart, helpful, and concise.
        Keep answers short and precise, maximum 2-3 sentences.
        Do not use emojis or special symbols in your response."""

    chat = client.chat.completions.create(
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ],
        model="llama-3.3-70b-versatile",
    )
    return chat.choices[0].message.content

# ===== VOICE RECOGNITION =====
def listen_and_respond():
    global last_language
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("MIRA: Listening... 👂")
        set_mood("cool")
        try:
            audio = recognizer.listen(source, timeout=7, phrase_time_limit=12)
            user_text = recognizer.recognize_google(audio, language="id-ID,en-US")
            print(f"You: {user_text}")

            # Deteksi bahasa
            lang = detect_language(user_text)
            last_language = lang

            # Dapatkan respons AI
            response = ask_mira(user_text, lang)
            print(f"MIRA: {response}")

            # Bicara di thread terpisah
            thread_speak = threading.Thread(target=speak, args=(response, lang))
            thread_speak.daemon = True
            thread_speak.start()

        except sr.WaitTimeoutError:
            print("MIRA: No voice detected")
            set_mood("sad")
        except sr.UnknownValueError:
            msg = "Maaf, bisa diulang?" if last_language == "id" else "Sorry, could you repeat that?"
            thread_speak = threading.Thread(target=speak, args=(msg, last_language))
            thread_speak.daemon = True
            thread_speak.start()
        except Exception as e:
            print(f"Error: {e}")
            set_mood("sad")

# ===== PING KE ARDUINO =====
def send_ping():
    global ping_timer
    if time.time() - ping_timer > 1:
        arduino.write(b'P')
        ping_timer = time.time()

# ===== MAIN LOOP =====
print("✨ MIRA AI Assistant is online.")
print("Press SPACE to talk to MIRA, press Q to quit.\n")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    send_ping()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4, minSize=(80, 80))

    if len(faces) > 0 and not is_talking:
        faces = sorted(faces, key=lambda f: f[2]*f[3], reverse=True)
        (x, y, w, h) = faces[0]
        face_size = w * h

        if not prev_face_detected:
            set_mood("surprised")
            time.sleep(0.5)

        prev_face_detected = True

        if face_size > 25000:
            set_mood("happy")
            color = (0, 255, 0)
            label = "HAPPY"
        elif face_size > 10000:
            set_mood("cool")
            color = (255, 255, 0)
            label = "COOL"
        else:
            set_mood("sad")
            color = (0, 0, 255)
            label = "SAD"

        cv2.rectangle(frame, (x,y), (x+w,y+h), color, 2)
        cv2.putText(frame, label, (x, y-10),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
    else:
        if not is_talking:
            set_mood("sad")
        prev_face_detected = False

    cv2.putText(frame, "SPACE=talk | Q=quit", (10, 30),
               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 2)
    cv2.imshow('MIRA v2.0', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord(' ') and not is_talking:
        thread = threading.Thread(target=listen_and_respond)
        thread.daemon = True
        thread.start()

print("MIRA: Shutting down. Goodbye.")
cap.release()
arduino.close()
pygame.mixer.quit()
cv2.destroyAllWindows()s