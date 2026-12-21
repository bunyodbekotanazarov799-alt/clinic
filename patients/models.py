from django.db import models


class Patient(models.Model):
    full_name = models.CharField(max_length=120, verbose_name='F.I.Sh')
    age = models.PositiveIntegerField(default=30, verbose_name='Yoshi')
    diagnosis = models.CharField(max_length=200, verbose_name='Tashxis')
    doctor = models.CharField(max_length=20, choices=[('therapist', 'Terapevt'), ('surgeon', 'Xirurg'), ('cardio', 'Kardiolog'), ('neuro', 'Nevropatolog')], default='therapist', verbose_name='Shifokor')
    visit_date = models.DateField(verbose_name='Qabul sanasi')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqt")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = 'Bemor'
        verbose_name_plural = 'Bemorlar'

    def __str__(self):
        return str(self.full_name)
