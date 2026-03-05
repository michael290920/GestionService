from django.urls import path
from . import views


app_name = 'GestionService'

urlpatterns = [
    path ('',views.ServiceView.as_view(), name = 'service'),
    path ('service_list/',views.ServiceListView.as_view(), name ='service_list'),
    path ('<int:pk>/service_detail/', views.DetailServiceView.as_view(), name = 'service_detail'),
    path ('service_form/', views.CreateServiceView.as_view(), name = 'service_form'),
    path ('<int:pk>/update/', views.ServiceUpdateView.as_view(), name = 'update'),
    path ('<int:pk>/delete/', views.ServiceDeleteView.as_view(), name = 'delete'),
]