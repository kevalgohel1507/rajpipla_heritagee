from django.db import models
from django.contrib.auth.models import User
from ckeditor_uploader.fields import RichTextUploadingField
from django.urls import reverse
from django.utils.text import slugify # <-- ADDED: This was missing


class PalaceInfo(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextUploadingField()
    established_year = models.IntegerField()
    architectural_style = models.CharField(max_length=100)
    current_status = models.CharField(max_length=100) 
    main_image = models.ImageField(upload_to='images/palace/', default='images/palace-default.jpg')
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # ... rest of your model

    class Meta:
        verbose_name = "Palace Information"
        verbose_name_plural = "Palace Information"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(PalaceInfo, self).save(*args, **kwargs)

    def get_absolute_url(self):
        # <-- CORRECTED: Removed slug argument as the URL doesn't take one
        return reverse('heritage:history')


class HistoricalEvent(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextUploadingField()
    event_date = models.DateField()
    image = models.ImageField(upload_to='images/events/', blank=True, null=True, default='images/default-event.jpg')
    palace = models.ForeignKey(PalaceInfo, on_delete=models.CASCADE, related_name='historical_events')
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Historical Event"
        verbose_name_plural = "Historical Events"
        ordering = ['-event_date']

    def __str__(self):
        return f"{self.title} - {self.event_date}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(HistoricalEvent, self).save(*args, **kwargs)


class Gallery(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='images/gallery/')
    palace = models.ForeignKey(PalaceInfo, on_delete=models.CASCADE, related_name='gallery_images')
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
        ordering = ['-featured', '-created_at']

    def __str__(self):
        return self.title


class TouristInfo(models.Model):
    CATEGORY_CHOICES = [
        ('location', 'Location & Directions'),
        ('timing', 'Timings & Tickets'),
        ('attraction', 'Nearby Attractions'),
        ('accommodation', 'Accommodation'),
        ('dining', 'Dining Options'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = RichTextUploadingField()
    image = models.ImageField(upload_to='images/tourism/', blank=True, null=True)
    palace = models.ForeignKey(PalaceInfo, on_delete=models.CASCADE, related_name='tourist_info')
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Tourist Information"
        verbose_name_plural = "Tourist Information"

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(TouristInfo, self).save(*args, **kwargs)


class VirtualTour(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tour_type = models.CharField(max_length=50, choices=[('360', '360° View'), ('3d', '3D Model'), ('video', 'Video Tour')])
    file_url = models.URLField(blank=True, null=True)
    model_file = models.FileField(upload_to='3d_models/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='images/virtual_tours/')
    palace = models.ForeignKey(PalaceInfo, on_delete=models.CASCADE, related_name='virtual_tours')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Virtual Tour"
        verbose_name_plural = "Virtual Tours"

    def __str__(self):
        return self.title


class Event(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextUploadingField()
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images/events/')
    palace = models.ForeignKey(PalaceInfo, on_delete=models.CASCADE, related_name='events')
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Event"
        verbose_name_plural = "Events"
        ordering = ['start_date']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super(Event, self).save(*args, **kwargs)

    def get_absolute_url(self):
        # <-- ADDED: This method is needed for the booking redirect
        return reverse('heritage:event_detail', kwargs={'event_slug': self.slug})


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_resolved = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"


# <-- ADDED: New model for event bookings
class Booking(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='bookings')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=15)
    number_of_tickets = models.PositiveIntegerField(default=1)
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.event.title} ({self.number_of_tickets} tickets)'