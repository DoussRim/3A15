from django.urls import path
from . import views
urlpatterns = [
    path('hello/',views.Hello),
    path('list_med/',views.list_medecin,name="list_medecin"),
    path('detail_med/<int:doctot_id>',views.details_medecin,name="detail"),
    path('GenericList/',views.Affiche.as_view()),
    path("patients/", views.ListPatient.as_view(), name="liste_patients"),
    # path("detailRDV/<int:patient_id>",views.,name="mes_rdv")
    path("detailRDV/<int:patient_id>",views.DetPatient.as_view(),name="mes_rdv"),
    path('cancel_rdv/<int:pk>',views.Cancel_rdv,name="cancel_RDV"),
    path('cupdate_rdv/<int:pk>',views.UpdateRDV.as_view(),name="update_RDV"),

]
