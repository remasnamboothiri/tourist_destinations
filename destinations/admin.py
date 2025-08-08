from django.contrib import admin

# Register your models here.

from .models import Destination, DestinationImage

class DestinationImageInline(admin.TabularInline):
    model = DestinationImage
    extra = 1

@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['place_name', 'state', 'district', 'weather', 'created_at']
    list_filter = ['weather', 'state', 'created_at']
    search_fields = ['place_name', 'state', 'district']
    inlines = [DestinationImageInline]
    
    fieldsets = (
        (None, {
            'fields': ('place_name', 'weather')
        }),
        ('Location', {
            'fields': ('state', 'district', 'google_map_link')
        }),
        ('Description', {
            'fields': ('description',)
        }),
    )

@admin.register(DestinationImage)
class DestinationImageAdmin(admin.ModelAdmin):
    list_display = ['destination', 'caption', 'uploaded_at']
    list_filter = ['uploaded_at']

