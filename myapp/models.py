from django.db import models
from django.utils.timezone import now
from django.utils import timezone
from datetime import datetime
from django.urls import reverse
# Create your models here.
STATUS = (
    (0,"Draft"),
    (1,"Publish")
)

RASHI_CHOICES = [
    ('mesh', 'मेष'), ('vrishabh', 'वृषभ'), ('mithun', 'मिथुन'), ('kark', 'कर्क'),
    ('singh', 'सिंह'), ('kanya', 'कन्या'), ('tula', 'तुला'), ('vrischik', 'वृश्चिक'),
    ('dhanu', 'धनु'), ('makar', 'मकर'), ('kumbh', 'कुंभ'), ('meen', 'मीन')
]

PERIOD_CHOICES = [
    ('daily', 'दैनिक'),
    ('weekly', 'साप्ताहिक'),
    ('monthly', 'मासिक'),
    ('yearly', 'वार्षिक'),
]

class Rashifal(models.Model):
    rashi = models.CharField(max_length=20, choices=RASHI_CHOICES)
    period = models.CharField(max_length=20, choices=PERIOD_CHOICES)
    date = models.DateField()
    prediction = models.TextField()

    def __str__(self):
        return f"{self.rashi} - {self.period} - {self.date}"
