from django.contrib import admin
from .models import Songsp
from django.utils.html import format_html

# Register your models here.

@admin.register(Songsp)
class SongspAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'duration', 'display_image', 'has_audio')
    list_filter = ('artist',)
    search_fields = ('title', 'artist')
    readonly_fields = ('display_image',)
    
    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 50px; max-width: 50px;" />', obj.image.url)
        return "No Image"
    display_image.short_description = 'Image Preview'
    
    def has_audio(self, obj):
        return bool(obj.audio_file or obj.audio_link)
    has_audio.boolean = True
    has_audio.short_description = 'Has Audio'