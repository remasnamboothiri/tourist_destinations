from django.db import models

# Create your models here.

from django.urls import reverse

class Destination(models.Model):
    WEATHER_CHOICES = [
        ('Sunny', 'Sunny'),
        ('Pleasant	', 'Pleasant'),
        ('Rainy/Monsoon', 'Rainy/Monsoon'),
        ('Cool & Misty', 'Cool & Misty'),
        ('Partly Cloudy', 'Partly Cloudy'),
        ('Tropical', 'Tropical'),
        ('Forest Climate', 'Forest Climate'),
        ('Windy', 'Windy'),
        ('Coastal Breeze', 'Coastal Breeze'),
        
        
    ]
    
    place_name = models.CharField(max_length=200, verbose_name="Place Name")
    weather = models.CharField(max_length=20, choices=WEATHER_CHOICES)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    google_map_link = models.URLField(verbose_name="Google Map Link")
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Tourist Destination"
        verbose_name_plural = "Tourist Destinations"
    
    def __str__(self):
        return f"{self.place_name}, {self.district}, {self.state}"
    
    def get_absolute_url(self):
        return reverse('destination_detail', kwargs={'pk': self.pk})

class DestinationImage(models.Model):
    destination = models.ForeignKey(
        Destination, 
        on_delete=models.CASCADE, 
        related_name='images'
    )
    image = models.ImageField(upload_to='destination_images/')
    caption = models.CharField(max_length=200, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['uploaded_at']
    
    def __str__(self):
        return f"Image for {self.destination.place_name}"
