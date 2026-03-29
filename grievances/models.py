# grievances/models.py
from django.db import models
from django.utils.crypto import get_random_string

class Grievance(models.Model):
    STATUS_CHOICES = [
        ('Pending Review', 'Pending Review'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    ticket_id = models.CharField(max_length=20, unique=True, blank=True)
    student_uid = models.CharField(max_length=128)
    student_name = models.CharField(max_length=255)
    student_email = models.EmailField()
    category = models.CharField(max_length=100)
    subject = models.CharField(max_length=255)
    description = models.TextField()
    attached_image = models.TextField(blank=True, null=True) # Storing Base64 string for simplicity
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Pending Review')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.ticket_id:
            year = self.created_at.year if self.created_at else '2026'
            self.ticket_id = f"#TC-{year}-{get_random_string(4).upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.ticket_id} - {self.subject}"