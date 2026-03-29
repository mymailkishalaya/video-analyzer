# 🎥 Video Transcript & Summary Generator

A Streamlit app that extracts transcripts from YouTube videos and generates elaborated key points using OpenAI's APIs.

## Features

✨ **Core Features:**
- 📥 Extract video information from YouTube URLs
- 🎙️ Generate transcripts using:
  - YouTube's built-in captions (if available)
  - OpenAI Whisper API (for videos without captions)
- 💡 Generate elaborated key points using GPT-3.5
- 📄 Download transcripts and summaries

## How It Works

1. **Video Extraction** - Parses YouTube URLs and fetches video metadata
2. **Transcript Generation** - Attempts to extract captions from YouTube first; if unavailable, uses Whisper API
3. **Summary Generation** - Uses GPT-3.5 to create comprehensive summaries with key points

## Getting Started

### Step 1: Install Python

[Follow the same steps as Price Checker App](../Price%20Checker%20App/SETUP.md)

### Step 2: Get API Keys

You'll need an OpenAI API key:

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (save it somewhere safe)
5. Paste it in the Streamlit app when prompted

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the App

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Usage

1. **Paste OpenAI API Key** in the sidebar
2. **Enter YouTube URL**
3. **Click "Analyze"**
4. Wait for:
   - Video info extraction (fast)
   - Transcript generation (few minutes for long videos)
   - Key points generation (1-2 minutes)
5. **Download** transcript and summary as files

## Project Structure

```
Video Analyzer App/
├── app.py                      # Main Streamlit app
├── video_processor.py          # YouTube video handling
├── transcript_generator.py     # Transcript generation
├── summary_generator.py        # Key points generation
├── requirements.txt            # Dependencies
├── README.md                   # This file
└── SETUP.md                    # Setup instructions
```

## API Requirements & Costs

### OpenAI API (Required)
- **Whisper API**: ~$0.006 per minute of audio
- **GPT-3.5 API**: ~$0.0005 per 1K input tokens, $0.0015 per 1K output tokens

*Example cost for a 1-hour video: ~$0.40 for transcription + ~$0.10 for summary = ~$0.50*

## Troubleshooting

### "ModuleNotFoundError" for yt-dlp or openai
```bash
pip install yt-dlp openai
```

### FFmpeg not found error
- Install FFmpeg from https://ffmpeg.org/download.html
- Add to PATH (Windows setup will guide you)

### YouTube video not found
- Make sure URL is valid and public
- Some videos may be age-restricted or region-blocked

### Whisper transcription is slow
- This is normal for long videos (1 hour = ~5 minutes)
- YouTube captions are much faster if available

## Deployment

To deploy this app publicly:

1. Push to GitHub (same steps as Price Checker App)
2. Go to https://share.streamlit.io/
3. Create new app and select this repository
4. Add secrets in Streamlit Cloud settings:
   - OPENAI_API_KEY: Your OpenAI key

## Features Coming Soon 🚀

- SharePoint video support
- Timestamp-based key points
- Multiple language support
- Custom prompt templates
- Video chapters detection

## License

MIT License - Free to use!

---

**Built with:**
- 🎬 [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube downloader
- 🤖 [OpenAI API](https://platform.openai.com) - Whisper & GPT-3.5
- 🎨 [Streamlit](https://streamlit.io) - Web UI
