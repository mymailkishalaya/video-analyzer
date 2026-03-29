import os
from openai import OpenAI

def generate_key_points(transcript):
    """
    Generate elaborated key points from transcript using OpenAI Claude/GPT
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        return None
    
    try:
        client = OpenAI(api_key=api_key)
        
        # Truncate transcript if too long (to avoid token limits)
        max_chars = 10000
        if len(transcript) > max_chars:
            transcript = transcript[:max_chars] + "..."
        
        prompt = f"""
Please analyze the following video transcript and create a comprehensive summary with elaborated key points.

Format the response as:
## 📌 Main Topic
[Brief description of what the video is about]

## 🎯 Key Points

### 1. [Point Title]
[Elaborate explanation with examples or details from the transcript]

### 2. [Point Title]
[Elaborate explanation with examples or details from the transcript]

### 3. [Point Title]
[Elaborate explanation with examples or details from the transcript]

[Continue with more points as needed]

## 💡 Key Takeaways
- Takeaway 1
- Takeaway 2
- Takeaway 3

---

TRANSCRIPT:
{transcript}
"""
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at analyzing video content and creating clear, elaborated summaries with key points that capture the most important information."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Error generating key points: {e}")
        return None

def generate_detailed_summary(transcript, summary_type="comprehensive"):
    """
    Generate different types of summaries
    
    Args:
        transcript: The video transcript
        summary_type: 'comprehensive', 'brief', or 'bullet_points'
    """
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        return None
    
    try:
        client = OpenAI(api_key=api_key)
        
        if summary_type == "brief":
            prompt = f"Create a brief 2-3 sentence summary of this transcript:\n\n{transcript[:3000]}"
        elif summary_type == "bullet_points":
            prompt = f"Create a list of 5-10 bullet points summarizing the key ideas from this transcript:\n\n{transcript[:3000]}"
        else:  # comprehensive
            prompt = f"Create a comprehensive summary with sections and elaborated details from this transcript:\n\n{transcript[:5000]}"
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at creating clear and informative summaries."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=1500
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        print(f"Error generating summary: {e}")
        return None
