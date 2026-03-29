import os
import yt_dlp
import openai
from video_processor import get_youtube_captions
import tempfile

def generate_transcript(youtube_url):
    """
    Generate transcript from YouTube video using OpenAI Whisper API
    
    Falls back to YouTube captions if Whisper is not available
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        return "❌ No OpenAI API key provided"
    
    try:
        # First, try to get captions from YouTube
        if get_youtube_captions(youtube_url):
            return extract_youtube_captions(youtube_url)
        
        # If no captions, download audio and use Whisper
        return transcribe_with_whisper(youtube_url, api_key)
    
    except Exception as e:
        print(f"Error generating transcript: {e}")
        return None

def extract_youtube_captions(youtube_url):
    """
    Extract captions directly from YouTube if available
    """
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'skip_download': True,
            'writesubtitles': True,
            'subtitlesformat': 'vtt',
            'outtmpl': 'temp_subtitles',
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            
            if info.get('subtitles'):
                # Get English subtitles
                subs = info['subtitles'].get('en') or info['subtitles'].get('en-US')
                if subs and len(subs) > 0:
                    # Convert VTT subtitles to plain text
                    transcript = convert_vtt_to_text(subs[0]['data'])
                    return transcript
    except Exception as e:
        print(f"Error extracting YouTube captions: {e}")
    
    return None

def convert_vtt_to_text(vtt_data):
    """Convert VTT subtitle format to plain text"""
    lines = vtt_data.split('\n')
    transcript = []
    
    for line in lines:
        # Skip timing info and metadata
        if '-->' not in line and not line.startswith('WEBVTT') and line.strip():
            # Remove HTML tags
            text = line.replace('<v ', '').replace('<c>', '').replace('</c>', '').replace('>', '')
            if text.strip():
                transcript.append(text)
    
    return '\n'.join(transcript)

def transcribe_with_whisper(youtube_url, api_key):
    """
    Transcribe using OpenAI Whisper API
    
    Note: This requires downloading the audio first
    """
    try:
        # Set OpenAI API key
        openai.api_key = api_key
        
        # Download audio from YouTube
        with tempfile.TemporaryDirectory() as temp_dir:
            ydl_opts = {
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
                'outtmpl': os.path.join(temp_dir, 'audio'),
                'quiet': True,
            }
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([youtube_url])
            
            # Find the downloaded audio file
            audio_file = None
            for file in os.listdir(temp_dir):
                if file.endswith('.mp3'):
                    audio_file = os.path.join(temp_dir, file)
                    break
            
            if not audio_file:
                return "❌ Could not extract audio from video"
            
            # Transcribe with Whisper API
            with open(audio_file, 'rb') as f:
                transcript_response = openai.Audio.transcribe(
                    model="whisper-1",
                    file=f,
                    language="en"
                )
            
            return transcript_response['text']
    
    except Exception as e:
        print(f"Error in Whisper transcription: {e}")
        return f"❌ Error transcribing: {str(e)}"
