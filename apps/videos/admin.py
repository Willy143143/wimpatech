
from django.contrib import admin
from .models import Video


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'video_type',
        'is_featured',
        'is_active',
        'created_at',
    )

    list_filter = (
        'video_type',
        'is_featured',
        'is_active',
    )

    search_fields = ('title', 'description')

    list_editable = ('is_featured', 'is_active')

    readonly_fields = ('created_at',)
