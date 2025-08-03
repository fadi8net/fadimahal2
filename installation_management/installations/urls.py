from django.urls import path
from . import views  # استيراد من الدليل الحالي

app_name = 'installations'

urlpatterns = [
    path('', views.installation_list, name='list'),
    path('add/', views.installation_create, name='create'),
    path('<int:pk>/', views.installation_detail, name='detail'),
    path('<int:pk>/update/', views.installation_update, name='update'),
    path('<int:pk>/delete/', views.installation_delete, name='delete'),
]