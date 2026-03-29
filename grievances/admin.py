# grievances/admin.py
from django.contrib import admin
from .models import Grievance

@admin.register(Grievance)
class GrievanceAdmin(admin.ModelAdmin):
    list_display = ('ticket_id', 'student_name', 'category', 'status', 'created_at')
    list_filter = ('status', 'category', 'created_at')
    search_fields = ('ticket_id', 'student_name', 'student_email', 'subject')
    
    # Define which fields cannot be edited
    readonly_fields = ('ticket_id', 'student_uid', 'student_name', 'student_email', 'category', 'subject', 'description', 'attached_image', 'created_at', 'updated_at')
    
    # Allow admins to ONLY change the status
    def get_readonly_fields(self, request, obj=None):
        if obj: 
            return self.readonly_fields
        return self.readonly_fields