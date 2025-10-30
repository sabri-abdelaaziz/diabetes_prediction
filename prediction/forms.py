from django import forms
from .models import Patient, PredictionResult

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['first_name', 'last_name', 'age', 'gender', 'email']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name'
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter last name'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter age'
            }),
            'gender': forms.Select(attrs={
                'class': 'form-control'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email (optional)'
            }),
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None:
            if age < 0:
                raise forms.ValidationError("Age cannot be negative.")
            if age > 120:
                raise forms.ValidationError("Please enter a valid age.")
        return age

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if first_name:
            if len(first_name) < 2:
                raise forms.ValidationError("First name must be at least 2 characters long.")
            if not first_name.isalpha() and not ' ' in first_name:
                raise forms.ValidationError("First name should only contain letters.")
        return first_name.title()

    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if last_name:
            if len(last_name) < 2:
                raise forms.ValidationError("Last name must be at least 2 characters long.")
            if not last_name.isalpha() and not ' ' in last_name:
                raise forms.ValidationError("Last name should only contain letters.")
        return last_name.title()

class PredictionForm(forms.ModelForm):
    # Health Conditions
    high_blood_pressure = forms.BooleanField(
        required=False,
        label='High Blood Pressure',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    high_cholesterol = forms.BooleanField(
        required=False,
        label='High Cholesterol',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    cholesterol_check = forms.BooleanField(
        required=False,
        label='Had Cholesterol Check in Past 5 Years',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    bmi = forms.FloatField(
        min_value=10,
        max_value=60,
        label='BMI',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        help_text='Body Mass Index (kg/m²)'
    )
    smoker = forms.BooleanField(
        required=False,
        label='Smoker',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    stroke = forms.BooleanField(
        required=False,
        label='Ever Had Stroke',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    heart_disease_or_attack = forms.BooleanField(
        required=False,
        label='Heart Disease or Heart Attack',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    # Lifestyle
    physical_activity = forms.BooleanField(
        required=False,
        label='Physical Activity in Past 30 Days',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    eats_fruits = forms.BooleanField(
        required=False,
        label='Consumes Fruits Daily',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    eats_vegetables = forms.BooleanField(
        required=False,
        label='Consumes Vegetables Daily',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    heavy_alcohol_consumption = forms.BooleanField(
        required=False,
        label='Heavy Alcohol Consumption',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    # Healthcare Access
    has_healthcare_access = forms.BooleanField(
        required=False,
        label='Has Healthcare Coverage',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    avoided_doctor_due_to_cost = forms.BooleanField(
        required=False,
        label='Avoided Doctor Due to Cost',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    # Health Status
    general_health = forms.ChoiceField(
        choices=PredictionResult.GENERAL_HEALTH_CHOICES,
        label='General Health',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    mental_health_days = forms.IntegerField(
        min_value=0,
        max_value=30,
        label='Days Mental Health Not Good',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        help_text='Number of days in the past 30 days'
    )
    physical_health_days = forms.IntegerField(
        min_value=0,
        max_value=30,
        label='Days Physical Health Not Good',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        help_text='Number of days in the past 30 days'
    )
    difficulty_walking = forms.BooleanField(
        required=False,
        label='Difficulty Walking or Climbing Stairs',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

    # Demographics
    sex = forms.BooleanField(
        required=False,
        label='Sex (Check for Male)',
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        help_text='Check for Male, uncheck for Female'
    )
    age_category = forms.IntegerField(
        min_value=1,
        max_value=13,
        label='Age Category',
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        help_text='Age category (1-13)'
    )
    education_level = forms.ChoiceField(
        choices=PredictionResult.EDUCATION_CHOICES,
        label='Education Level',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    income_level = forms.ChoiceField(
        choices=PredictionResult.INCOME_CHOICES,
        label='Income Level',
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = PredictionResult
        fields = [
            'high_blood_pressure', 'high_cholesterol', 'cholesterol_check', 'bmi',
            'smoker', 'stroke', 'heart_disease_or_attack', 'physical_activity',
            'eats_fruits', 'eats_vegetables', 'heavy_alcohol_consumption',
            'has_healthcare_access', 'avoided_doctor_due_to_cost', 'general_health',
            'mental_health_days', 'physical_health_days', 'difficulty_walking',
            'sex', 'age_category', 'education_level', 'income_level'
        ]

    def clean(self):
        cleaned_data = super().clean()
        
        # BMI validation
        bmi = cleaned_data.get('bmi')
        if bmi is not None:
            if bmi < 10:
                self.add_error('bmi', 'BMI seems too low. Please verify.')
            elif bmi > 60:
                self.add_error('bmi', 'BMI seems too high. Please verify.')
        
        # Mental and Physical health days validation
        mental_health_days = cleaned_data.get('mental_health_days')
        if mental_health_days is not None and (mental_health_days < 0 or mental_health_days > 30):
            self.add_error('mental_health_days', 'Days must be between 0 and 30.')
            
        physical_health_days = cleaned_data.get('physical_health_days')
        if physical_health_days is not None and (physical_health_days < 0 or physical_health_days > 30):
            self.add_error('physical_health_days', 'Days must be between 0 and 30.')
            
        return cleaned_data 