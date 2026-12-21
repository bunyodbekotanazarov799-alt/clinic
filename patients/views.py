from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PatientForm
from .models import Patient


def patient_list(request):
    q = request.GET.get("q", "").strip()
    items = Patient.objects.all()
    if q:
        items = items.filter(Q(full_name__icontains=q) | Q(diagnosis__icontains=q))
    return render(request, "patients/patient_list.html", {"items": items, "q": q})


def patient_detail(request, pk):
    obj = get_object_or_404(Patient, pk=pk)
    return render(request, "patients/patient_detail.html", {"obj": obj})


def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm()
    return render(request, "patients/patient_form.html", {"form": form, "heading": "Yangi bemor qo'shish"})


def patient_update(request, pk):
    obj = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        form = PatientForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect("patient_detail", pk=obj.pk)
    else:
        form = PatientForm(instance=obj)
    return render(request, "patients/patient_form.html", {"form": form, "heading": "Bemorni tahrirlash"})


def patient_delete(request, pk):
    obj = get_object_or_404(Patient, pk=pk)
    if request.method == "POST":
        obj.delete()
        return redirect("patient_list")
    return render(request, "patients/patient_confirm_delete.html", {"obj": obj})
