from django.db import models


class ContactInformation(models.Model):
    phone_display = models.CharField(max_length=100)
    phone_link = models.CharField(max_length=30)
    email = models.EmailField()
    office_address = models.CharField(max_length=255)
    website_url = models.URLField()
    website_display = models.CharField(max_length=100)

    class Meta:
        verbose_name = "contact information"
        verbose_name_plural = "contact information"

    def __str__(self):
        return self.email


from django.db import models


class Inquiry(models.Model):
    SERVICE_CHOICES = [
        ("corporate", "Corporate Security"),
        ("industrial", "Industrial Security"),
        ("commercial", "Commercial Security"),
        ("residential", "Residential Security"),
        ("event", "Event & Special Security"),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=30)
    email = models.EmailField(max_length=100)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES)
    message = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return f"{self.name} - {self.get_service_display()} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"