from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView
from django.urls import reverse_lazy
import joblib
import numpy as np
import os
from django.conf import settings
from .models import Patient, PredictionResult
from .forms import PatientForm, PredictionForm

def home(request):
    total_patients = Patient.objects.count()
    total_predictions = PredictionResult.objects.count()
    recent_predictions = PredictionResult.objects.select_related('patient').order_by('-created_at')[:5]
    
    context = {
        'total_patients': total_patients,
        'total_predictions': total_predictions,
        'recent_predictions': recent_predictions,
    }
    return render(request, 'prediction/home.html', context)

class PatientListView(ListView):
    model = Patient
    template_name = 'prediction/patient_list.html'
    context_object_name = 'patients'
    ordering = ['-created_at']
    paginate_by = 10

class PatientDetailView(DetailView):
    model = Patient
    template_name = 'prediction/patient_detail.html'
    context_object_name = 'patient'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['predictions'] = self.object.predictions.all()
        return context

class PatientCreateView(CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'prediction/patient_form.html'
    success_url = reverse_lazy('patient-list')

    def form_valid(self, form):
        try:
            response = super().form_valid(form)
            messages.success(self.request, f'Patient {form.instance.first_name} {form.instance.last_name} was created successfully!')
            return response
        except Exception as e:
            messages.error(self.request, f'Error creating patient: {str(e)}')
            return self.form_invalid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)

def predict_diabetes(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            try:
                prediction_result = form.save(commit=False)
                prediction_result.patient = patient
                
                # Load the model from the static/models directory
                model_path = os.path.join(settings.BASE_DIR, 'static', 'models', 'diabetes_model.joblib')
                model = joblib.load(model_path)
                
                # Prepare input features in the correct order
                features = np.array([[
                    form.cleaned_data['high_blood_pressure'],
                    form.cleaned_data['high_cholesterol'],
                    form.cleaned_data['cholesterol_check'],
                    form.cleaned_data['bmi'],
                    form.cleaned_data['smoker'],
                    form.cleaned_data['stroke'],
                    form.cleaned_data['heart_disease_or_attack'],
                    form.cleaned_data['physical_activity'],
                    form.cleaned_data['eats_fruits'],
                    form.cleaned_data['eats_vegetables'],
                    form.cleaned_data['heavy_alcohol_consumption'],
                    form.cleaned_data['has_healthcare_access'],
                    form.cleaned_data['avoided_doctor_due_to_cost'],
                    int(form.cleaned_data['general_health']),
                    form.cleaned_data['mental_health_days'],
                    form.cleaned_data['physical_health_days'],
                    form.cleaned_data['difficulty_walking'],
                    form.cleaned_data['sex'],
                    form.cleaned_data['age_category'],
                    int(form.cleaned_data['education_level']),
                    int(form.cleaned_data['income_level'])
                ]])
                
                # Make prediction
                try:
                    prediction = model.predict(features)
                    prediction_proba = model.predict_proba(features)
                    
                    prediction_result.prediction = bool(prediction[0])
                    prediction_result.prediction_probability = prediction_proba[0][1]
                    prediction_result.save()
                    
                    messages.success(request, 'Prediction completed successfully!')
                    return redirect('prediction-result', pk=prediction_result.id)
                except Exception as e:
                    messages.error(request, f'Error during prediction: {str(e)}')
            except Exception as e:
                messages.error(request, f'Error loading model: {str(e)}')
    else:
        form = PredictionForm()
    
    context = {
        'form': form,
        'patient': patient
    }
    return render(request, 'prediction/predict_form.html', context)

class PredictionResultView(DetailView):
    model = PredictionResult
    template_name = 'prediction/prediction_result.html'
    context_object_name = 'prediction'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        prediction = self.object
        context['risk_level'] = 'High' if prediction.prediction_probability > 0.7 else \
                               'Medium' if prediction.prediction_probability > 0.3 else 'Low'
        return context
