from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.core.validators import MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
# Create your models here.
class User(AbstractUser):
    pass
# def Verif_date(value):
#     if value>= timezone.localdate():
#         raise ValidationError("La date doit être antérieur à la date d'aujourd'hui")
Phone_validator=RegexValidator(
    regex=r"^\d{8}$",
    message="Le numéro de téléphone doit contenir 8 chiffres!"
        )
class Patient(User):
    national_id=models.CharField('CIN',max_length=8,unique=True,
                                 validators=[
                                     RegexValidator(
                                         regex=r"^\d{8}$",
                                         message="CIN doit contenir 8 chiffres!"
                                     )
                                 ])
    phone=models.CharField(max_length=8,
                           validators=[Phone_validator])
    # Méthode 1:
    # birth_date=models.DateField('Date Naissance',validators=[Verif_date])
     # Méthode 2:
    birth_date=models.DateField('Date Naissance')
    def clean(self):
        if self.birth_date and  self.birth_date >= timezone.localdate():
            raise ValidationError({
            "birth_date":"La date doit être antérieur à la date d'aujourd'hui"
        })
    class Meta:
        # verbose_name="Patient"
        verbose_name_plural="Patient"
class Spetiality(models.Model):
    # ref=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=9,unique=True)
    def __str__(self):
        return f"la spécialité est : {self.name}"
class Doctor(User):
    license_number=models.CharField("Numéro d'insc à l'ordre",
                                    max_length=6,unique=True,
                                    validators=[MinLengthValidator(6,
                                             message="Numéro doit être égale à 6!")])
    phone=models.CharField(max_length=8,
                               validators=[Phone_validator])
    spetialities=models.ManyToManyField(
        Spetiality,
        related_name="doctors",
        blank=True,verbose_name="spécialités"
    )
    class Meta:
        
        verbose_name_plural="Doctor"