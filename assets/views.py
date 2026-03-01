from django.shortcuts import render
import csv
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from .models import Asset, MaintenanceLog
from .forms import MaintenanceForm # We will create this next

def asset_list(request):
    asset_list = Asset.objects.all().order_by('-created_at')
    
    # Part 1: Pagination (5 per page)
    paginator = Paginator(asset_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'assets/asset_list.html', {'page_obj': page_obj})

# Part 3: CSV Export
def export_assets_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="asset_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['Asset Name', 'Type', 'Cost', 'Assigned User'])

    assets = Asset.objects.all()
    for asset in assets:
        user = asset.assigned_to.username if asset.assigned_to else "Unassigned"
        writer.writerow([asset.name, asset.asset_type, asset.cost, user])

    return response

# Part 2: Add Maintenance
def add_maintenance(request, asset_id):
    asset = get_object_or_404(Asset, id=asset_id)
    if request.method == "POST":
        form = MaintenanceForm(request.POST)
        if form.is_valid():
            maintenance = form.save(commit=False)
            maintenance.asset = asset
            maintenance.save()
            return redirect('asset_list')
    else:
        form = MaintenanceForm(initial={'asset': asset})
    
    return render(request, 'assets/maintenance_form.html', {'form': form, 'asset': asset})
