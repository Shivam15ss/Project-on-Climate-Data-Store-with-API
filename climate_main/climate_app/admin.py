from django.contrib import admin

from .models import ClimateData


# Register your models here.
@admin.register(ClimateData)
class Admin(admin.ModelAdmin):
    list_display = ('valid_time', 'latitude', 'longitude',
                    'ssrd', 'number', 'expver', 'id')
    search_fields = ('valid_time', 'latitude', 'longitude')
