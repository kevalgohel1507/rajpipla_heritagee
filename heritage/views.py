# D:\MASTER\rajpipla\rajpipla\heritage\views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from django.db.models import Q
from .models import (
    PalaceInfo, HistoricalEvent, Gallery, TouristInfo, 
    VirtualTour, Event, ContactMessage, Booking
)
from .forms import ContactForm, BookingForm


def home(request):
    palace_info = PalaceInfo.objects.first()
    featured_gallery = Gallery.objects.filter(featured=True).exclude(image__exact='').exclude(image__isnull=True)[:6]
    upcoming_events = Event.objects.filter(
        start_date__gte=timezone.now()
    ).exclude(image__exact='').exclude(image__isnull=True)[:3]
    latest_historical_events = HistoricalEvent.objects.all()[:3]
    context = {
        'palace_info': palace_info,
        'featured_gallery': featured_gallery,
        'upcoming_events': upcoming_events,
        'latest_historical_events': latest_historical_events,
    }
    return render(request, 'home.html', context)


class GalleryListView(ListView):
    model = Gallery
    template_name = 'gallery.html'
    context_object_name = 'gallery_images'
    paginate_by = 12
    
    def get_queryset(self):
        self.palace = PalaceInfo.objects.first()
        if self.palace:
            return Gallery.objects.filter(palace=self.palace)
        return Gallery.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['palace'] = getattr(self, 'palace', None)
        return context


class TourGuideListView(ListView):
    model = TouristInfo
    template_name = 'tour_guide.html'
    context_object_name = 'tourist_info'
    
    def get_queryset(self):
        self.palace = PalaceInfo.objects.first()
        if self.palace:
            return TouristInfo.objects.filter(palace=self.palace)
        return TouristInfo.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['palace'] = getattr(self, 'palace', None)
        return context


class VirtualTourListView(ListView):
    model = VirtualTour
    template_name = 'virtual_tour.html'
    context_object_name = 'virtual_tours'
    
    def get_queryset(self):
        self.palace = PalaceInfo.objects.first()
        if self.palace:
            return VirtualTour.objects.filter(palace=self.palace)
        return VirtualTour.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['palace'] = getattr(self, 'palace', None)
        return context


class EventListView(ListView):
    model = Event
    template_name = 'events.html'
    context_object_name = 'events'
    paginate_by = 6
    
    def get_queryset(self):
        self.palace = PalaceInfo.objects.first()
        if self.palace:
            return Event.objects.filter(palace=self.palace)
        return Event.objects.none()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['palace'] = getattr(self, 'palace', None)
        return context


class EventDetailView(DetailView):
    model = Event
    template_name = 'event_detail.html'
    context_object_name = 'event'
    slug_url_kwarg = 'event_slug'

    def get_context_data(self, **kwargs):
        # FIX: Corrected the method name from get_custom_context_data to get_context_data
        context = super().get_context_data(**kwargs)
        context['booking_form'] = BookingForm()
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.event = self.object
            booking.save()
            messages.success(request, 'Your booking was successful! A confirmation has been sent to your email.')
            return redirect(self.object.get_absolute_url())
        else:
            context = self.get_context_data()
            context['booking_form'] = form
            messages.error(request, 'Please correct the errors below.')
            return self.render_to_response(context)


class ContactView(CreateView):
    model = ContactMessage
    form_class = ContactForm
    template_name = 'contact.html'
    success_url = reverse_lazy('heritage:contact')
    
    def form_valid(self, form):
        messages.success(self.request, 'Your message has been sent successfully. We will get back to you soon!')
        return super().form_valid(form)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['palace'] = PalaceInfo.objects.first()
        return context


def search(request):
    query = request.GET.get('q')
    results = {} 
    
    if query:
        results = {
            'palaces': PalaceInfo.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)),
            'historical_events': HistoricalEvent.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)),
            'galleries': Gallery.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)),
            'tourist_info': TouristInfo.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)),
            'events': Event.objects.filter(Q(title__icontains=query) | Q(description__icontains=query)),
        }
    
    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'search_results.html', context)


class HistoryDetailView(DetailView):
    model = PalaceInfo
    template_name = 'history.html'
    context_object_name = 'palace'
    
    def get_object(self):
        return PalaceInfo.objects.first()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.object:
            context['historical_events'] = HistoricalEvent.objects.filter(palace=self.object)
        else:
            context['historical_events'] = HistoricalEvent.objects.none()
        return context