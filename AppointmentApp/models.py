from django.db import models
from django.core.validators import FileExtensionValidator
from AccountApp.models import Doctor,Patient

# Create your models here.
class Appointment(models.Model):
    # ref=models.IntegerField(primary_key=True)
    class Status(models.TextChoices):
        PENDING="PENDING","En attente"
        CONFIRMED="CONFIRMED","Confirmé"
        CANCELLED="CANCELLED",'Annulé'
    reason=models.TextField("Motif")
    prescription=models.FileField(
        "Ordonnace",
        blank=True,
        upload_to='prescription/',
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])]
    )
    status=models.CharField(max_length=10,
                    choices=Status.choices,
                    default=Status.PENDING     
                            )
    duration_minute=models.PositiveIntegerField(
        "durée(minutes)",
        default=30
    )
    appointment_date=models.DateTimeField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    doctor=models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        # on_delete=models.SET_NULL,
        # null=True,
        related_name="appointments",
        verbose_name="particien"
    )
    patien=models.ForeignKey(
            Patient,
            on_delete=models.CASCADE,
            related_name="appointments",
            verbose_name="demandeur"
        )