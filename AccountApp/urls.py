from django.urls import path
from . import views
urlpatterns = [
    path('hello/',views.Hello),
    path('list_med/',views.list_medecin,name="list_medecin"),
    path('detail_med/<int:doctot_id>',views.details_medecin,name="detail")
]
