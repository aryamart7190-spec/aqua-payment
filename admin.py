from django.contrib import admin
from .models import Page,Event,MediaItem,LibraryBook,ContactMessage
@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display=("title","menu_label","show_in_menu","menu_order","updated_at")
    list_editable=("show_in_menu","menu_order"); search_fields=("title","content"); prepopulated_fields={"slug":("title",)}
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display=("title","event_date","location","is_featured"); list_filter=("is_featured","event_date"); search_fields=("title","description"); prepopulated_fields={"slug":("title",)}
@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display=("title","media_type","published","created_at"); list_filter=("media_type","published")
@admin.register(LibraryBook)
class LibraryBookAdmin(admin.ModelAdmin):
    list_display=("title","author","is_free","published"); list_filter=("is_free","published")
@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display=("name","email","subject","created_at","is_read"); list_filter=("is_read","created_at"); readonly_fields=("name","email","subject","message","created_at")
