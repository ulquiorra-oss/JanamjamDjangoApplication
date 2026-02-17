from django.contrib import admin
from .models import TextRecord

@admin.register(TextRecord)
class TextRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'content_preview', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('content',)
    
    def content_preview(self, obj):
        return obj.content[:75] + "..." if len(obj.content) > 75 else obj.content
    content_preview.short_description = 'Content Preview'
