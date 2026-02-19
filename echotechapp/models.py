from django.db import models

# Create your models here.
class Contact(models.Model):
    fullname=models.CharField(max_length=30)
    email=models.EmailField()
    message=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
    phonenumber=models.CharField(max_length=30)