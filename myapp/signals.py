from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import User, Profile, ActivityLog


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(
            user=instance,
            bio=f"Салом {instance.username}! Хуш омадӣ ба сайти мо"
        )


@receiver(post_save, sender=User)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            subject="Хуш омадед!",
            message=f"Салом {instance.username}, ташаккур барои сабти ном!",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[instance.email],
            fail_silently=True,
        )


@receiver(post_save, sender=Profile)
def set_default_avatar(sender, instance, created, **kwargs):
    if created and not instance.avatar:
        instance.avatar = 'avatars/0.png'  
        instance.save()


@receiver(post_save, sender=Profile)
def log_profile_update(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(user=instance.user, action="Profile created")
    else:
        ActivityLog.objects.create(user=instance.user, action="Profile updated")

