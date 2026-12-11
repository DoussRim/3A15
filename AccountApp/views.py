from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Doctor,Patient
from AppointmentApp.models import Appointment
from django.shortcuts import get_object_or_404
from django.views.generic import *
from django.views.decorators.http import require_POST
from django.urls import reverse_lazy
# Create your views here.
def Hello(request):
    return HttpResponse("Bonjour <b>3A15</b>")
def list_medecin(request):
    doctor_list=Doctor.objects.all()#requête select * from Doctor
    # contexte={'doctor':doctor_list}
    doctor_list=Doctor.objects.all().order_by('-license_number')
    return render(request,"list_medecin.html",context={'doctor':doctor_list})
    # return render(request,"list_medecin.html",contexte)
def details_medecin(request,doctot_id):
        # doctor_id=Doctor.objects.get(doctot_id)
        doctor=get_object_or_404(Doctor,pk=doctot_id)
        rdvs=doctor.appointments.select_related("patien")
        return render(request,"detail_medecin.html",
                      {'doc':doctor,
                       'appointments':rdvs})
class Affiche(ListView):
    model=Doctor
    # template_name="list_medecin.html"
    context_object_name='doctor'
class ListPatient(ListView):
    model = Patient
    template_name = "Patient/patient_list.html"
    context_object_name = "patients"
class DetPatient(ListView):
    template_name="Patient/mes_rdv.html"
    context_object_name="rdvs"
    def get_queryset(self):
        self.patient=get_object_or_404(Patient,pk=self.kwargs["patient_id"])
        return (Appointment.objects
                .filter(patien=self.patient)
                .select_related('doctor')
                .order_by("appointment_date"))
    def get_context_data(self, **kwargs):
         context= super().get_context_data(**kwargs)
         context['patient']=self.patient
         return context
@require_POST
def Cancel_rdv(request,pk):
    rdv=get_object_or_404(Appointment,pk=pk)
    if rdv.status != Appointment.Status.CANCELLED:
        rdv.status = Appointment.Status.CANCELLED
        rdv.save(update_fields=['status','updated_at'])
    return redirect('mes_rdv',patient_id=rdv.patien_id)
class UpdateRDV(UpdateView):
    model=Appointment
    fields=["appointment_date","reason"]
    template_name="RDV/rdv_form.html"
    success_url=reverse_lazy('mes_rdv')
    
    
        
        
        
    