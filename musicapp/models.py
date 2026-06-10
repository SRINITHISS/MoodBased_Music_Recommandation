from django.db import models


class MoodHistory(models.Model):
    MOOD_CHOICES = [
        ("happy", "Happy 😊"),
        ("sad", "Sad 😢"),
        ("energetic", "Energetic ⚡"),
        ("calm", "Calm 😌"),
        ("romantic", "Romantic 💕"),
        ("angry", "Angry 😠"),
        ("focused", "Focused 🎯"),
    ]

    mood = models.CharField(max_length=20, choices=MOOD_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.mood} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
