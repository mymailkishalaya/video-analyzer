# 🚀 GETTING STARTED - Video Analyzer App Setup

## Step 1: Install Python (If Not Already Installed)

Follow the instructions in [Price Checker App SETUP](../Price%20Checker%20App/SETUP.md#step-1-install-python)

## Step 2: Get OpenAI API Key

You MUST get an OpenAI API key for this app to work.

### How to Get Your API Key:

1. **Go to:** https://platform.openai.com/api-keys
2. **Sign up** or **Log in** with your OpenAI account
   - Free trial accounts get $5 credit
   - You can use this for ~10-15 videos
3. **Click "Create new secret key"**
4. **Copy the key** (you won't see it again!)
5. **Keep it safe** - don't share it with anyone

### Setting Up Your Key:

When you run the app:
1. You'll see a **"🔑 OpenAI API Key"** field in the sidebar
2. Paste your key there
3. The key stays in YOUR browser (never saved)

## Step 3: Install FFmpeg (Required for Audio)

Whisper transcription needs FFmpeg to extract audio from videos.

### For Windows:

**Option A: Download & Install (Easiest)**
1. Go to https://ffmpeg.org/download.html
2. Download the **Windows build**
3. Extract the ZIP file somewhere (e.g., `C:\ffmpeg`)
4. **Add to PATH:**
   - Open **Environment Variables** (search in Windows)
   - Click **Environment Variables** button
   - Under "System variables", click **Path** → **Edit**
   - Click **New** and add: `C:\ffmpeg\bin`
   - Click OK and restart Windows

**Option B: Automatic (Using Chocolatey)**
```bash
choco install ffmpeg
```

**Verify Installation:**
```bash
ffmpeg -version
```

You should see the version number if it's installed correctly.

## Step 4: Install Project Dependencies

1. Open VS Code terminal: `Ctrl + ``
2. Make sure you're in the Video Analyzer App folder
3. Run:
   ```
   pip install -r requirements.txt
   ```

This will install:
- Streamlit - Web framework
- yt-dlp - YouTube downloader
- OpenAI - Whisper + GPT API
- python-dotenv - Environment variables

## Step 5: Run the App

```bash
streamlit run app.py
```

Your app will open at `http://localhost:8501`

## Step 6: Test with a YouTube Video

1. **Paste your OpenAI API Key** in the sidebar
2. **Paste a YouTube URL** (try a short video first, ~5 min)
3. **Click "Analyze"**
4. Wait for output

**Example videos to test:**
- Short TED talks (5-10 min)
- Educational YouTube videos
- Tutorial videos
- News clips

## 🎯 Expected Behavior

### First Run:
1. **"📥 Extracting video information..."** (2-3 seconds)
2. **"🎙️ Generating transcript..."** 
   - If video has captions: 5-10 seconds
   - If using Whisper: Several minutes (depends on video length)
3. **"💡 Generating elaborated key points..."** (1-2 minutes)
4. You'll see the full transcript and summary

### Downloads:
- Click **"📥 Download Transcript"** to save as `.txt`
- Click **"📥 Download Summary"** to save as `.md` (Markdown)

## 💰 Cost Information

OpenAI charges for API usage:

| Service | Cost |
|---------|------|
| Whisper (per min) | $0.006 |
| GPT-3.5 (per 1K tokens) | $0.0005 input, $0.0015 output |

**Example Costs:**
- 5-min video: ~$0.05
- 30-min video: ~$0.25
- 1-hour video: ~$0.50

You have a **$5 free credit** for testing!

## 🔧 Troubleshooting

### "FFmpeg not found"
**Solution:** Install FFmpeg (Step 3 above) and restart VS Code

### "Invalid API key"
**Solution:** 
- Check you copied the FULL key with no extra spaces
- Go to https://platform.openai.com/api-keys and verify it's valid
- Try creating a new key if the old one expired

### "ModuleNotFoundError: No module named 'yt_dlp'"
**Solution:** Run `pip install -r requirements.txt` again

### "Whisper transcription is very slow"
**This is normal!**
- 5 min video = ~30 seconds
- 30 min video = ~3 minutes
- 1 hour video = ~6 minutes
- **Just wait, don't close the app!**

### "Video not found / Invalid URL"
**Check:**
- URL is complete (includes `https://`)
- Video is not private/age-restricted
- Video is not deleted or region-blocked

### "OpenAI quota exceeded"
**Solution:**
- You've used your $5 free credit
- Add a payment method at https://platform.openai.com/account/billing/overview
- Set usage limits to avoid surprise charges

## 🎓 Next Steps

1. ✅ Test with a few videos
2. 📖 Read the full README.md
3. 🚀 Deploy to GitHub (instructions below)
4. 🌐 Deploy to Streamlit Cloud

## 📤 Deploy to GitHub

### 1. Initialize Git (First Time Only)

```bash
git init
git add .
git commit -m "Initial commit: Video Analyzer App"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/video-analyzer.git
git push -u origin main
```

### 2. Deploy to Streamlit Cloud

1. Go to https://share.streamlit.io/
2. Click "New app"
3. Select your GitHub repo (`video-analyzer`)
4. Select `app.py` as main file
5. Click Deploy
6. **Add secret in your app settings:**
   - Key: `OPENAI_API_KEY`
   - Value: Your OpenAI key

Your app will be live at:
```
https://share.streamlit.io/YOUR_USERNAME/video-analyzer/main/app.py
```

## ✅ You're All Set!

You now have a working YouTube transcript generator! 🎉

**Have questions?** Check README.md for more details.
