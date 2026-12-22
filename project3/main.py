import os, speech, commands, news
def main():
    speech.speak("Initialising Jarvis.")
    while True:
        cmd = speech.listen().strip().strip('"').strip().lower()
        if not cmd:
            continue
        try:
            if cmd.startswith("open"):
                key = cmd.replace("open", "").strip().strip('"').strip().split()[0]
                if key in commands.SITES:
                    os.system(f"termux-open {commands.SITES[key]}")
                else:
                    speech.speak("Sorry, I don't know this website. You can check and add it to the SITES dictionary in commands.py.")
            elif cmd.startswith("play"):
                key = cmd.replace("play", "").strip().strip('"').strip().split()[0]
                if key in commands.MUSIC:
                    os.system(f"termux-open {commands.MUSIC[key]}")
                else:
                    speech.speak("Sorry, I don't know this track. You can check and add it to the MUSIC dictionary in commands.py.")
            elif "news" in cmd:
                news.read_news(cmd)
        except IndexError:
            speech.speak("Please say the name after the command.")
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")
