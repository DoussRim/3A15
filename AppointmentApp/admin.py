from django.contrib import admin
from .models import Appointment
from django.utils import timezone
from datetime import timedelta
# Register your models here.
class AppointmentInline(admin.TabularInline):
    model=Appointment
    fields=('appointment_date','doctor','duration_minute','status')
    extra=0
    show_change_link=True
class FilterDate(admin.SimpleListFilter):
    title="Appointment Date"
    parameter_name="date_range"
    def lookups(self, request, model_admin):
        return [
            ('today',"Aujourd'hui"),
            ('week','Cette Semaine'),
            ('upcoming','A venir')
        ]
    def queryset(self, request, queryset):
        today=timezone.localdate()
        if self.value()=="today":
            return queryset.filter(appointment_date__date=today)
        elif self.value()=="week":
            monday=today-timedelta(days=today.weekday())
            sunday=monday+timedelta(days=6)
            return queryset.filter(appointment_date__date__range=(monday,sunday))
        elif self.value()=="upcoming":
            return queryset.filter(appointment_date__gt=today)
        return queryset
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display=("reason",
               "status",
               'appointment_date')
    list_per_page=1
    
    search_fields=['status']
    ordering=["-appointment_date"]
    list_filter=["status","doctor",FilterDate]
    @admin.action(description="Confirmez le RDV selec")
    def Confirm_status(self,request,queryset):
        query=queryset.update(status=Appointment.Status.CONFIRMED,
                              updated_at=timezone.now()
                              )
        self.message_user(request,f"{query} rendez vous confirmé(s)")
    actions=["Confirm_status"]
    fieldsets=(
        ('Participants',{'fields':('doctor','patien')}),
        ('Planification',{'fields':(
            'appointment_date',"duration_minute", "status"
        )}),
        ('Dossier',{'fields':(
            'reason','prescription'
        )}),
        ('Suivi', {"fields": ("created_at", "updated_at")}),
    )
    readonly_fields=['created_at','updated_at']
# admin.site.register(Appointment,AppointmentAdmin)