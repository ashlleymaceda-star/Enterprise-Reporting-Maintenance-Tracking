from django.urls import path
from . import views

urlpatterns = [
    path('', views.asset_list, name='asset_list'),
    path('export/', views.export_assets_csv, name='export_assets_csv'),
    path('maintenance/add/<int:asset_id>/', views.add_maintenance, name='add_maintenance'),
]