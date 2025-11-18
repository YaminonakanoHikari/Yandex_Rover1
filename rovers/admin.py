from django.contrib import admin
from .models import Rover

@admin.register(Rover)
class RoverAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'model', 'launch_date')  # <-- было lunch_date, исправлено
    list_display_links = ('id', 'name')
    search_fields = ('name', 'model')
  