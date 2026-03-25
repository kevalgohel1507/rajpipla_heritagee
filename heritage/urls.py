# D:\MASTER\rajpipla\rajpipla\heritage\urls.py

from django.urls import path
from . import views

# This line creates the 'heritage' namespace
app_name = 'heritage'

urlpatterns = [
    path('', views.home, name='home'),
    path('history/', views.HistoryDetailView.as_view(), name='history'),
    path('gallery/', views.GalleryListView.as_view(), name='gallery'),
    path('tour-guide/', views.TourGuideListView.as_view(), name='tour_guide'),
    path('virtual-tour/', views.VirtualTourListView.as_view(), name='virtual_tour'),
    path('events/', views.EventListView.as_view(), name='events'),
    path('events/<slug:event_slug>/', views.EventDetailView.as_view(), name='event_detail'),
    
    # This line correctly names the URL 'contact' within the 'heritage' app
    path('contact/', views.ContactView.as_view(), name='contact'),
    
    path('search/', views.search, name='search'),
]