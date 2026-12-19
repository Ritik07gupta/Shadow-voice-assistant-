# Shadow-voice-assistant-
# 🎙️ Shadow – Python Voice Assistant

**Shadow** is a voice assistant built with Python, similar to Alexa or Google Assistant. Say the wake word **"shadow"**, then speak a command. Shadow can open websites, play songs, read the news, tell jokes, and answer general questions using OpenAI.

---

## ✨ Features

- 🗣️ **Wake word:** responds when you say "shadow"
- 👋 **Greeting:** wishes you good morning, afternoon or evening when it starts
- 🌐 **Open websites:** Google, Facebook, YouTube and LinkedIn
- 🎵 **Play songs:** opens songs from your own music library on YouTube
- 📰 **Latest news:** reads news headlines out loud using NewsAPI
- 😂 **Jokes:** tells a random joke
- 🤖 **AI answers:** any other question is answered by OpenAI (GPT-3.5)
- 😴 **Sleep command:** say "you can sleep" to close the assistant

## 🛠️ Built With

| Library | Purpose |
| --- | --- |
| `SpeechRecognition` | Converts your voice to text |
| `PyAudio` | Lets Python use your microphone |
| `gTTS` | Converts text to speech (Google Text-to-Speech) |
| `pygame` | Plays the spoken audio |
| `pyttsx3` | Offline text-to-speech (backup voice) |
| `openai` | AI answers for general questions |
| `requests` | Fetches news from NewsAPI |
| `pyjokes` | Random jokes |
| `webbrowser` | Opens websites and songs (built into Python) |

## 📂 Project Structure

```
shadow-voice-assistant/
│
├── main.py            # Main program (assistant logic)
├── musiclibrary.py    # Song names and their YouTube links
├── requirements.txt   # List of libraries to install
├── .gitignore         # Files Git should ignore
└── README.md          # Project description
```

## ⚙️ Requirements

- Python 3.8 or newer
- A working **microphone**
- An **internet connection** (speech recognition and text-to-speech need it)
- An **OpenAI API key** – get one at [platform.openai.com](https://platform.openai.com/)
- A **NewsAPI key** (free) – get one at [newsapi.org](https://newsapi.org/)

## 🚀 How to Run

**1. Download the project**
```bash
git clone https://github.com/YOUR-USERNAME/shadow-voice-assistant.git
cd shadow-voice-assistant
```

**2. Install the libraries**
```bash
pip install -r requirements.txt
```
> If `PyAudio` fails to install on Windows, try `pip install pipwin` and then `pipwin install pyaudio`.

**3. Add your API keys**

Your keys are secret, so never write them directly in the code or upload them to GitHub. Save them as environment variables instead.

- **Windows** (Command Prompt):
  ```
  setx OPENAI_API_KEY "your-openai-key"
  setx NEWS_API_KEY "your-newsapi-key"
  ```
  Close and reopen the terminal after this.

- **Mac / Linux:**
  ```bash
  export OPENAI_API_KEY="your-openai-key"
  export NEWS_API_KEY="your-newsapi-key"
  ```

**4. Start the assistant**
```bash
python main.py
```

## 🎮 How to Use

1. Run the program. Shadow will greet you.
2. Say **"shadow"**. It replies "Yes sir".
3. Now say your command.

| Say this | What happens |
| --- | --- |
| "Open Google" / "Open YouTube" / "Open Facebook" / "Open LinkedIn" | Opens the website in your browser |
| "Play skyfall" | Plays the song from your music library |
| "Tell me latest news" | Reads out news headlines |
| "Tell me a joke" | Tells a joke |
| "You can sleep" | Closes the assistant |
| Anything else (e.g. "What is coding?") | Answered by OpenAI |

## 🎵 Adding Your Own Songs

Open `musiclibrary.py` and add a song name with its link:

```python
music = {
    "skyfall": "https://www.youtube.com/watch?v=DeumyOzKqgI",
    "your song": "https://www.youtube.com/watch?v=XXXXXXXXXXX",
}
```

Then say "play" followed by the first word of the song name. Use a single-word name (for example `"stealth"`), because the assistant only reads the first word after "play".

## 🔮 Future Improvements

- [ ] Handle songs that are not in the library without crashing
- [ ] Weather and time commands
- [ ] Better wake-word detection
- [ ] A simple graphical interface

## ⚠️ Notes

- The assistant needs a quiet room for the best voice recognition.
- OpenAI usage may cost money depending on your plan.
- Never share your API keys publicly.

## 👤 Author

**Ritik Gupta**
GitHub: [@Ritik07gupta](https://github.com/Ritik07gupta)

---

⭐ If you like this project, please give it a star!
