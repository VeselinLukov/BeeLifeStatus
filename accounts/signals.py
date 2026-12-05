from django.db.models.signals import post_save
from django.dispatch.dispatcher import receiver
from accounts.models import Profile
from beelifestatus import settings


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)
