from django.contrib import admin
from .models import (
    PalaceInfo, HistoricalEvent, Gallery, TouristInfo, 
    VirtualTour, Event, ContactMessage, Booking # <-- Add Booking here
)


@admin.register(PalaceInfo)
class PalaceInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'established_year', 'architectural_style', 'current_status')
    list_filter = ('architectural_style', 'current_status')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(HistoricalEvent)
class HistoricalEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_date', 'palace')
    list_filter = ('event_date', 'palace')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'event_date'


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'palace', 'featured', 'created_at')
    list_filter = ('featured', 'created_at', 'palace')
    search_fields = ('title', 'description')


@admin.register(TouristInfo)
class TouristInfoAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'palace')
    list_filter = ('category', 'palace')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(VirtualTour)
class VirtualTourAdmin(admin.ModelAdmin):
    list_display = ('title', 'tour_type', 'palace', 'created_at')
    list_filter = ('tour_type', 'created_at', 'palace')
    search_fields = ('title', 'description')


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'start_date', 'end_date', 'location', 'palace')
    list_filter = ('start_date', 'palace')
    search_fields = ('title', 'description', 'location')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'start_date'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    actions = ['mark_as_resolved', 'mark_as_unresolved']
    
    def mark_as_resolved(self, request, queryset):
        queryset.update(is_resolved=True)
    mark_as_resolved.short_description = "Mark selected messages as resolved"
    
    def mark_as_unresolved(self, request, queryset):
        queryset.update(is_resolved=False)
    mark_as_unresolved.short_description = "Mark selected messages as unresolved"


# <-- ADDED: Registration for the new Booking model -->
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('event', 'name', 'email', 'number_of_tickets', 'booked_at')
    list_filter = ('event', 'booked_at')
    search_fields = ('name', 'email', 'event__title')