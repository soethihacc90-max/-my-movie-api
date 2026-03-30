from flask import Flask, request, jsonify
import yt_dlp
import os

app = Flask(__name__)

@app.route('/movies', methods=['GET'])
def get_movies():
    category = request.args.get('type', 'international') 
    
    keywords = {
        'action': 'full movie action english 2026',
        'cartoon': 'full animation movies for kids 2026',
        'international': 'latest hollywood full movies 2026'
    }
    
    search_query = keywords.get(category, category + " full movie")

    ydl_opts = {
        'quiet': True,
        'extract_flat': True,
        'force_generic_extractor': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            results = ydl.extract_info(f"ytsearch50:{search_query}", download=False)
            videos = []
            for entry in results['entries']:
                if entry.get('id'):
                    videos.append({
                        "title": entry.get('title'),
                        "video_id": entry.get('id'),
                        "thumbnail": f"https://img.youtube.com/vi/{entry.get('id')}/0.jpg",
                        "url": f"https://www.youtube.com/watch?v={entry.get('id')}"
                    })
            return jsonify(videos)
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
