# grievances/signals.py
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from .models import Grievance

@receiver(post_save, sender=Grievance)
def send_grievance_notifications(sender, instance, created, **kwargs):
    if created:
        # SENDING TO SUFIYAN
        send_mail(
            subject=f"New Grievance Lodged: {instance.ticket_id}",
            message=f"A new grievance has been submitted.\n\n"
                    f"Student: {instance.student_name}\n"
                    f"Subject: {instance.subject}\n\n"
                    f"Please log in to the Admin Panel to review.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['sufiyan@tetsocollege.edu.in'], # Sufiyan's Email
            fail_silently=True,
        )

        
    # This part handles updates (when Sufiyan changes the status in Admin)
    elif hasattr(instance, '_old_status') and instance._old_status != instance.status:
        send_mail(
            subject=f"Update: Grievance {instance.ticket_id}",
            message=f"Dear Student,\n\nThe status of your grievance '{instance.subject}' "
                    f"has been updated to: {instance.status}.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[instance.student_email], # Goes back to the student
            fail_silently=True,
        )