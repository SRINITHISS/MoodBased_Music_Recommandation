from django.shortcuts import render, redirect
from django.conf import settings
from .models import MoodHistory
import requests

MOOD_TAGS = {
    "happy":     "happy",
    "sad":       "sad",
    "energetic": "energetic",
    "calm":      "chill",
    "romantic":  "romantic",
    "angry":     "angry",
    "focused":   "study",
}

MOOD_COLORS = {
    "happy":     "#FFD700",
    "sad":       "#6495ED",
    "energetic": "#FF4500",
    "calm":      "#90EE90",
    "romantic":  "#FF69B4",
    "angry":     "#DC143C",
    "focused":   "#9370DB",
}


def get_lastfm_tracks(mood):
    api_key = settings.LASTFM_API_KEY
    tag = MOOD_TAGS.get(mood, mood)
    url = "https://ws.audioscrobbler.com/2.0/"
    params = {
        "method": "tag.gettoptracks",
        "tag": tag,
        "api_key": api_key,
        "format": "json",
        "limit": 12,
    }
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    tracks = []
    for item in data.get("tracks", {}).get("track", []):
        artist = item.get("artist", {}).get("name", "")
        name = item.get("name", "")
        image_list = item.get("image", [])
        image = next((img["#text"] for img in reversed(image_list) if img.get("#text")), None)
        spotify_url = f"https://open.spotify.com/search/{requests.utils.quote(name + ' ' + artist)}"
        tracks.append({
            "name": name,
            "artist": artist,
            "image": image,
            "url": item.get("url", "#"),
            "spotify_url": spotify_url,
            "preview_url": None,
        })
    return tracks


def home(request):
    moods = MoodHistory.MOOD_CHOICES
    recent_history = MoodHistory.objects.all()[:5]
    return render(request, "musicapp/home.html", {
        "moods": moods,
        "recent_history": recent_history,
    })


def recommendations(request):
    mood = request.GET.get("mood")
    if not mood or mood not in MOOD_TAGS:
        return redirect("home")

    MoodHistory.objects.create(mood=mood)

    tracks = []
    error = None

    try:
        tracks = get_lastfm_tracks(mood)
    except Exception as e:
        error = f"Could not fetch tracks: {str(e)}"

    mood_label = dict(MoodHistory.MOOD_CHOICES).get(mood, mood)
    color = MOOD_COLORS.get(mood, "#333")

    return render(request, "musicapp/recommendations.html", {
        "mood": mood,
        "mood_label": mood_label,
        "color": color,
        "tracks": tracks,
        "error": error,
    })
