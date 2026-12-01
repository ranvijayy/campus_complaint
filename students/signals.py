from django.db.models.signals import post_save
from django.contrib.auth.models import User 
from .models import profile
from django.dispatch import receiver
from rest_framework.authtoken.models import Token


@receiver(post_save,sender=User)
def create_auth_token(sender, instance=None, created=False,**kwargs):
    if created:
        profile.objects.create(profile = instance)
        Token.objects.get_or_create(user = instance)