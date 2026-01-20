from django.contrib.gis.db import models

class Detection(models.Model):
    DETECTION_TYPES = [
        ('dumping', 'Illegal Dumping'),
        ('construction', 'Unauthorized Construction'),
        ('vegetation', 'Green Cover Loss'),
    ]

    # The specific type of alert
    detection_type = models.CharField(max_length=50, choices=DETECTION_TYPES)
    
    # The satellite used (e.g., "Sentinel-2 L2A")
    satellite_source = models.CharField(max_length=100, default="Sentinel-2")
    
    # The exact location on Earth (Latitude/Longitude)
    location = models.PointField() 
    
    # Name of the area (e.g., "Mazeras, Kilifi")
    area_name = models.CharField(max_length=200)
    
    # The actual date the satellite took the picture
    capture_date = models.DateField()
    
    # A link to the satellite image snippet (we will generate this later)
    image_url = models.URLField(blank=True, null=True)

    # Simple description
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.detection_type} at {self.area_name}"
