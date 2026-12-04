from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
from django.shortcuts import get_object_or_404
# Create your views here.
def Hello(request):
    return HttpResponse("Bonjour <b>3A15</b>")
def list_medecin(request):
    doctor_list=Doctor.objects.all()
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