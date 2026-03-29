import yt_dlp
from datetime import datetime

def extract_video_info(youtube_url):
    """
    Extract video information from YouTube URL using yt-dlp
    """
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=False)
            
            return {
                'title': info.get('title', 'Unknown'),
                'duration': format_duration(info.get('duration', 0)),
                'channel': info.get('uploader', 'Unknown'),
                'upload_date': format_date(info.get('upload_date', '')),
                'video_id': info.get('id', ''),
                'description': info.get('description', ''),
                'thumbnail': info.get('thumbnail', ''),
            }
    except Exception as e:
        print(f"Error extracting video info: {e}")
        return None

def format_duration(seconds):
    """Convert seconds to HH:MM:SS format"""
    if not seconds:
        return "Unknown"
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    
    if hours > 0:
        return f"{int(hours)}h {int(minutes)}m {int(secs)}s"
    else:
        return f"{int(minutes)}m {int(secs)}s"

def format_date(date_str):
    """Format date string from YYYYMMDD to readable format"""
    if not date_str or len(date_str) < 8:
        return "Unknown"
    
    try:
        date_obj = datetime.strptime(date_str, "%Y%m%d")
        return date_obj.strftime("%B %d, %Y")
    except:
        return date_str

def get_youtube_captions(video_url):
    """
    Try to get captions from YouTube if available
    Falls back to Whisper if not available
    """
    try:
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'writesubtitles': True,
            'subtitlesformat': 'vtt',
        }
        
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            
            if info.get('subtitles'):
                # Get English subtitles if available
                subtitles = info['subtitles'].get('en') or info['subtitles'].get('en-US')
                if subtitles:
                    return True  # Captions available
    except:
        pass
    
    return False  # No captions available
