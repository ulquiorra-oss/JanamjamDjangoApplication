from django.db import models

class TextRecord(models.Model):
    """Model to store text-based records"""
    content = models.TextField(help_text="Enter the text content")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Record {self.id}: {self.content[:50]}..."
    
    class Meta:
        ordering = ['-created_at']  # Most recent first
        verbose_name = "Text Record"
        verbose_name_plural = "Text Records"
