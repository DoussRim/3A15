from django.contrib import admin
from .models import *
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline
# Register your models here.
# admin.site.register(User)
@admin.register(Patient)
class PatienAdmin(UserAdmin):
    inlines=[AppointmentInline]
admin.site.register(Doctor)
    
# admin.site.register(Patient)
admin.site.register(Spetiality)