from django.db import models

# Create your models here.
ROLE_CHOICES = [
    ('guest', 'Гость'),
    ('client', 'Клиент'),
    ('manager', 'Менеджер'),
    ('admin', 'Администратор'),
]
role = models.CharField(max_length=15, choices=ROLE_CHOICES, default='guest')