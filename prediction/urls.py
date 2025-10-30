from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('patients/', views.PatientListView.as_view(), name='patient-list'),
    path('patient/add/', views.PatientCreateView.as_view(), name='patient-create'),
    path('patient/<int:pk>/', views.PatientDetailView.as_view(), name='patient-detail'),
    path('patient/<int:patient_id>/predict/', views.predict_diabetes, name='predict'),
    path('prediction/<int:pk>/', views.PredictionResultView.as_view(), name='prediction-result'),
] 