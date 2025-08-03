from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import Installation
from .forms import InstallationForm
from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import render
from django.utils import timezone


@login_required
def installation_list(request):
    installations = Installation.objects.all().order_by('-installation_date')
    return render(request, 'installations/list.html', {'installations': installations})

def installation_create(request):
    if request.method == 'POST':
        form = InstallationForm(request.POST, request.FILES)
        if form.is_valid():
            installation = form.save()
            messages.success(request, 'تم إضافة بيانات التركيب بنجاح')
            return redirect('installations:detail', pk=installation.pk)
    else:
        form = InstallationForm()
    return render(request, 'installations/form.html', {'form': form, 'title': 'إضافة تركيب جديد'})

def installation_detail(request, pk):
    installation = get_object_or_404(Installation, pk=pk)
    return render(request, 'installations/detail.html', {'installation': installation})

def installation_update(request, pk):
    installation = get_object_or_404(Installation, pk=pk)
    if request.method == 'POST':
        form = InstallationForm(request.POST, request.FILES, instance=installation)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث بيانات التركيب بنجاح')
            return redirect('installations:detail', pk=installation.pk)
    else:
        form = InstallationForm(instance=installation)
    return render(request, 'installations/form.html', {'form': form, 'title': 'تعديل بيانات التركيب'})

def installation_delete(request, pk):
    installation = get_object_or_404(Installation, pk=pk)
    if request.method == 'POST':
        installation.delete()
        messages.success(request, 'تم حذف بيانات التركيب بنجاح')
        return redirect('installations:list')
    return render(request, 'installations/confirm_delete.html', {'installation': installation})

def installation_report(request):
    today = timezone.now().date()
    monthly_data = Installation.objects.filter(
        installation_date__month=today.month
    ).aggregate(
        total_net=Sum('net_amount'),
        total_installations= Count('id')
    )

    context = {
        'monthly_data': monthly_data,
        'installations': Installation.objects.all().order_by('-installation_date')[:10]
    }
    return render(request, 'installations/report.html', context)