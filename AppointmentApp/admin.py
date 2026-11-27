from django.contrib import admin
from .models import Appointment
# Register your models here.
class AppointmentAdmin(admin.ModelAdmin):
    list_display=("reason",
               "status",
               'appointment_date')
    list_per_page=1
    search_fields=['status']
    ordering=["-appointment_date"]
    list_filter=["status","doctor"]
admin.site.register(Appointment,AppointmentAdmin)