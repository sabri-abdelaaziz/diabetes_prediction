from django.db import models
from django.utils import timezone

class Patient(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female')
    ]
    
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    email = models.EmailField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class PredictionResult(models.Model):
    GENERAL_HEALTH_CHOICES = [
        (1, 'Excellent'),
        (2, 'Very Good'),
        (3, 'Good'),
        (4, 'Fair'),
        (5, 'Poor')
    ]
    
    EDUCATION_CHOICES = [
        (1, 'Never attended school'),
        (2, 'Elementary'),
        (3, 'Some high school'),
        (4, 'High school graduate'),
        (5, 'Some college'),
        (6, 'College graduate')
    ]
    
    INCOME_CHOICES = [
        (1, 'Less than $10,000'),
        (2, '$10,000 to $15,000'),
        (3, '$15,000 to $20,000'),
        (4, '$20,000 to $25,000'),
        (5, '$25,000 to $35,000'),
        (6, '$35,000 to $50,000'),
        (7, '$50,000 to $75,000'),
        (8, '$75,000 or more')
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='predictions')
    
    # Health Conditions
    high_blood_pressure = models.BooleanField()
    high_cholesterol = models.BooleanField()
    cholesterol_check = models.BooleanField()
    bmi = models.FloatField()
    smoker = models.BooleanField()
    stroke = models.BooleanField()
    heart_disease_or_attack = models.BooleanField()
    
    # Lifestyle
    physical_activity = models.BooleanField()
    eats_fruits = models.BooleanField()
    eats_vegetables = models.BooleanField()
    heavy_alcohol_consumption = models.BooleanField()
    
    # Healthcare Access
    has_healthcare_access = models.BooleanField()
    avoided_doctor_due_to_cost = models.BooleanField()
    
    # Health Status
    general_health = models.IntegerField(choices=GENERAL_HEALTH_CHOICES)
    mental_health_days = models.IntegerField()  # Number of days mental health not good, 0-30
    physical_health_days = models.IntegerField()  # Number of days physical health not good, 0-30
    difficulty_walking = models.BooleanField()
    
    # Demographics
    sex = models.BooleanField(help_text='True for Male, False for Female')
    age_category = models.IntegerField()  # Age category (1-13)
    education_level = models.IntegerField(choices=EDUCATION_CHOICES)
    income_level = models.IntegerField(choices=INCOME_CHOICES)
    
    # Prediction Results
    prediction = models.BooleanField()
    prediction_probability = models.FloatField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Prediction for {self.patient} on {self.created_at.date()}"

    class Meta:
        ordering = ['-created_at']
