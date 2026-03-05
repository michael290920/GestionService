from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Services


class ServiceView(TemplateView):
    template_name = 'service.html'
    
    def get_context_data(self, **Kwargs):
        context = super().get_context_data(**Kwargs)
        context['message'] = ' Nous sommes mobilisés pour satisfaire vos moindre desire en vous offrant nos meilleurs services'
        return context


class ServiceListView(ListView):
    model = Services
    template_name = 'service_list.html'
    context_object_name = 'services'


class DetailServiceView(DetailView):
    model = Services
    template_name = 'service_detail.html'
    context_object_name = 'services'

class CreateServiceView(CreateView):
    model = Services
    fields = ['nom','description','prix']
    template_name = 'service_form.html'
    success_url = reverse_lazy('GestionService:service_list')

class ServiceUpdateView(UpdateView):
    model = Services
    fields = ['nom','description','prix']
    template_name = 'service_form.html'
    success_url = reverse_lazy('GestionService:service_list')


class ServiceDeleteView(DeleteView):
    model = Services
    template_name = 'service_delete.html'
    success_url = reverse_lazy('GestionService:service_list')






