from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient
from .forms import PatientForm

# Home Page
def home(request):

    search = request.GET.get('search')

    if search:
        patients = Patient.objects.filter(name__icontains=search)
    else:
        patients = Patient.objects.all()

    return render(request, 'hospitalapp/home.html', {'patients': patients})


# Add Patient
def add_patient(request):

    if request.method == "POST":
        form = PatientForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = PatientForm()

    return render(request, 'hospitalapp/form.html', {'form': form})


# Edit Patient
def edit_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)

        if form.is_valid():
            form.save()
            return redirect('home')

    else:
        form = PatientForm(instance=patient)

    return render(request, 'hospitalapp/form.html', {'form': form})


# Delete Patient
def delete_patient(request, pk):

    patient = get_object_or_404(Patient, pk=pk)

    if request.method == "POST":
        patient.delete()
        return redirect('home')

    return render(request, 'hospitalapp/delete.html', {'patient': patient})


# Welcome Page
def welcome(request):
    return render(request, 'hospitalapp/welcome.html')