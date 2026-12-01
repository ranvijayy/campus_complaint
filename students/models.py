from django.db import models
from django.contrib.auth.models import User

class complaint(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE , related_name="complaint")

    CATEGORY_CHOICES = [
    ('mess', 'Mess'),
    ('hostel', 'Hostel'),
    ('wifi', 'Wi-Fi'),
    ('classroom', 'Classroom'),
    ('other', 'Other'),
    ]
    STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('resolved', 'Resolved'),
    ]
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    image = models.ImageField(upload_to='complaints/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

class profile(models.Model):
    student = models.OneToOneField(User, on_delete=models.CASCADE, name="profile")
    profile_photo = models.ImageField(upload_to='profile/', null=True, blank=True)
    STUDENT_TYPE = [
        ('hostler','Hostler'),
        ('day schollar','Day Schollar'),
    ]
    student_category = models.CharField(max_length=20,choices=STUDENT_TYPE,blank=True,null=True)

