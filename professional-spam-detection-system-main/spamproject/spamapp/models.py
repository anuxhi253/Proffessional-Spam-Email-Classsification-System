from django.db import models

class ClassificationLog(models.Model):
    message = models.TextField()
    prediction = models.CharField(max_length=50)
    confidence = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.prediction} ({self.confidence}%) - {self.message[:30]}..."
