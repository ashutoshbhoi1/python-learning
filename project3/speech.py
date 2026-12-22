import subprocess, os, shlex
def speak(text):
    try:
        if (text):
            os.system(f"espeak-ng -s 130 -p 35 "+shlex.quote(text))
            print(text)
    except Exception as e:
        print(text)
        print(e)
def listen():
    try:
        print("listening...")
        result = subprocess.run("termux-speech-to-text", capture_output=True, text=True, timeout=30)
        return result.stdout.strip().strip('"').strip()
    except Exception as e:
        return ""
if __name__ == "__main__":
    text = listen()
    speak(text)
