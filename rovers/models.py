from django.db import models
from django.urls import reverse

class Rover(models.Model):
    name = models.CharField(max_length=100, blank=True)
    model = models.CharField(max_length=100, blank=True)
    description = models.TextField(blank=True)
    launch_date = models.DateField(null=True, blank=True)
    image = models.ImageField(upload_to='rovers/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name or f'{self.model} ({self.pk})'

    def get_absolute_url(self):
        return reverse('rover_detail', args=[str(self.pk)])