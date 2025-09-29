from django.db import models
from django.contrib.auth.models import User
import random
# Create your models here.

class Offer(models.Model):
    name = models.CharField(max_length=100)
    dec = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Career(models.Model):
    image = models.ImageField(null=True, blank=True)
    name_or_title = models.CharField(max_length=100)
    dec = models.TextField(max_length=100)
    offer = models.ForeignKey(Offer, on_delete=models.CASCADE)
    staff = models.ImageField(null=True, blank=True)
    is_active  = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name_or_title

    def imageURL(self):
        try:
            url = self.image.url
        except:
            url = ''
        return url

    def staffimageURL(self):
        try:
            url = self.staff.url
        except:
            url = ''
        return url


class Appointment(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.EmailField()
    dec = models.TextField()
    doc_name = models.CharField(max_length=100, null=True, blank=True)
    data = models.DateField(auto_now=True)
    time = models.TimeField(auto_now=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    message = models.TextField()

    def __str__(self):
        return self.name


class Room(models.Model):
    em_image = models.ImageField(null=True, blank=True)
    room_number = models.CharField(max_length=100, null=True, blank=True)
    room_location = models.CharField(max_length=100, null=True, blank=True)
    staff_ID = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    email = models.ImageField(null=True, blank=True)
    location = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField()
    check_in = models.DateField()
    check_out = models.DateField(null=True, blank=True)




