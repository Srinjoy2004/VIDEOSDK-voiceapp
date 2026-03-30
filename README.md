# 🤖 AI Voice Agent — Real Phone Calls with Gemini AI

An AI-powered voice agent that makes and receives **real phone calls** using Google Gemini AI, VideoSDK, and Twilio. The agent speaks **Bengali** and can hold natural conversations in real time.

---

## 🎯 What This Does

When someone receives or makes a call through this system, they are connected to a **live AI agent** powered by Google Gemini. The agent:
- Answers in **Bengali** 🇧🇩
- Understands and responds to natural speech
- Works on any real mobile/landline number

---

## 🏗️ Architecture

```
Your Phone ←→ Twilio ←→ VideoSDK ←→ Gemini AI
```

```
Caller speaks
     ↓
Twilio (phone network)
     ↓
VideoSDK (Speech → Text)
     ↓
Google Gemini AI (generates response)
     ↓
VideoSDK (Text → Speech)
     ↓
Twilio → Caller hears AI response
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python** | Core agent logic |
| **VideoSDK Agents** | AI agent framework + telephony |
| **Google Gemini** | AI brain (speech-to-speech) |
| **Twilio** | SIP trunk + phone number |
| **SIP Protocol** | Voice over IP communication |

---

## 📋 Prerequisites

- Python 3.10+
- [VideoSDK account](https://app.videosdk.live) (free)
- [Twilio account](https://twilio.com) (trial works)
- [Google AI Studio](https://aistudio.google.com) API key

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/Srinjoy2004/VIDEOSDK-voiceapp
cd ai-voice-agent
```

### 2. Create virtual environment

```bash
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Mac/Linux)
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Create a `.env` file in the root directory:

```env
VIDEOSDK_AUTH_TOKEN=your_videosdk_jwt_token_here
GOOGLE_API_KEY=your_google_gemini_api_key_here
VIDEOSDK_SECRET_KEY=your_videosdk_secret_key_here
```

#### How to get these keys:

**VideoSDK Token:**
1. Go to [app.videosdk.live](https://app.videosdk.live)
2. API Keys → Agent tab → Click 🔗 icon
3. Generate token (select 5 years expiry)
4. Copy the `eyJ...` token

**Google Gemini API Key:**
1. Go to [aistudio.google.com](https://aistudio.google.com)
2. Create API Key → Copy it

---

## 📞 Twilio Setup

### 1. Create a SIP Trunk
1. Twilio Console → Elastic SIP Trunking → Trunks → Create
2. Name it `TwilioVideoSDK`

### 2. Configure Termination
1. Click **Termination** tab
2. Set Termination SIP URI: `twliovideosdk.pstn.twilio.com`

### 3. Add Credentials
1. Termination → Authentication → Credential Lists → `+`
2. Create a credential list with username & password
3. Save the credentials

### 4. Link Phone Number
1. Twilio → Numbers tab in your trunk
2. Add your purchased Twilio number

---

## 🎛️ VideoSDK Dashboard Setup

### 1. Outbound Gateway
1. [app.videosdk.live](https://app.videosdk.live) → Telephony → Outbound Gateway
2. Create new gateway:
   - Name: `Twilio`
   - Phone Number: your Twilio number (e.g. `+12603454477`)
   - Address: `twliovideosdk.pstn.twilio.com`
   - Username: (from Twilio credential list)
   - Password: (from Twilio credential list)

### 2. Routing Rules
1. Telephony → Routing Rules → Create Rule
2. Link to your Agent ID: `MyTelephonyAgent`

---

## 🚀 Running the Agent

```bash
# Activate venv
.venv\Scripts\activate

# Start the agent
python main.py
```

You should see:
```
INFO: VideoSDK worker initialized successfully
INFO: Worker registered with backend: xxxx-xxxx
INFO: Running in backend registration mode
```

---

## 📱 Making a Test Call

1. Go to VideoSDK Dashboard → Telephony → Calls
2. Click **"Test Call"**
3. Enter your phone number
4. Select Outbound Gateway: `Twilio`
5. Click the 📞 call button
6. Answer your phone and talk to the AI!

---

## 🗣️ Agent Behavior

The agent is configured to:
- **Greet in Bengali:** *"হ্যালো! আমি আপনার AI অ্যাসিস্ট্যান্ট। আমি কীভাবে আপনাকে সাহায্য করতে পারি?"*
- **Always respond in Bengali**
- **Keep responses concise and friendly**
- **Farewell in Bengali:** *"ধন্যবাদ! আবার কথা হবে। ভালো থাকবেন!"*

---

## 📁 Project Structure

```
ai-voice-agent/
│
├── main.py              # Main agent code
├── requirements.txt     # Python dependencies
├── .env                 # API keys (never commit this!)
├── .gitignore           # Ignores .env and .venv
└── README.md            # This file
```

---

## 📦 Requirements

```txt
videosdk-agents==1.0.0
videosdk-plugins-google
python-dotenv
PyJWT
google-generativeai
```

---

## 🔒 .gitignore

Make sure your `.env` is never committed:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

---

## 🧠 How It Works

| Term | Explanation |
|------|-------------|
| **SIP** | Protocol for voice calls over internet |
| **SIP Trunk** | Virtual phone line between Twilio and VideoSDK |
| **Outbound Gateway** | Tells VideoSDK to use Twilio for making calls |
| **Termination URL** | VideoSDK's address where Twilio sends audio |
| **Routing Rule** | Links incoming calls to your Python agent |
| **STT** | Speech-to-Text: converts your voice to text |
| **TTS** | Text-to-Speech: converts AI response to voice |

---

## 🔧 Customization

### Change language
Update `instructions` in `MyVoiceAgent` and greeting in `on_enter()`:
```python
instructions="You are a helpful assistant. Always respond in Hindi."
```

### Change AI voice
```python
config=GeminiLiveConfig(
    voice="Puck",  # Options: Leda, Puck, Charon, Kore, Fenrir
    response_modalities=["AUDIO"]
)
```

### Change agent personality
```python
instructions="""You are a customer support agent for ABC Company.
Always be polite and professional.
Only answer questions related to our products."""
```

---

## ⚠️ Twilio Trial Limitations

- Can only call **verified numbers**
- To call any number: upgrade Twilio account
- To verify a number: Console → Phone Numbers → Verified Caller IDs

---

## 📚 References

- [VideoSDK Agents Docs](https://docs.videosdk.live/agents)
- [Twilio SIP Trunking](https://www.twilio.com/docs/sip-trunking)
- [Google Gemini Live API](https://ai.google.dev/gemini-api/docs/live)

---

## 🙏 Credits

Built with the help of:
- [VideoSDK.live](https://videosdk.live)
- [Google Gemini](https://deepmind.google/technologies/gemini/)
- [Twilio](https://twilio.com)

---

## 📄 License

MIT License — feel free to use and modify!
