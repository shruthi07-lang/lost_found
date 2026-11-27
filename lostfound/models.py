from django.db import models

class Item(models.Model):

    STATUS_CHOICES = [
        ('Lost', 'Lost'),
        ('Found', 'Found'),
    ]

    item_name = models.CharField(max_length=100)

    description = models.TextField()

    category = models.CharField(max_length=100)

    location = models.CharField(max_length=100)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    contact_name = models.CharField(max_length=100)

    contact_number = models.CharField(max_length=15)

    date_reported = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item_name

# Create your models here.
