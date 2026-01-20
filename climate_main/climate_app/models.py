# climate/models.py
from django.db import models


class ClimateData(models.Model):
    valid_time = models.DateTimeField(db_index=True)
    latitude = models.FloatField(db_index=True)
    longitude = models.FloatField(db_index=True)
    ssrd = models.FloatField(null=True)
    number = models.IntegerField(null=True)
    expver = models.CharField(max_length=16, null=True)
    id = models.AutoField(primary_key=True)


    class Meta:
        db_table = "climate_data1"  
        indexes = [
            models.Index(fields=['valid_time']),
            models.Index(fields=['latitude', 'longitude']),
        ]
        ordering = ['id']

