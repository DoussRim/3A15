from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor,Patient
from django.shortcuts import get_object_or_404
from django.views.generic import *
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
    