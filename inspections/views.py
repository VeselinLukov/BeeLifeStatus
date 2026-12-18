from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib import messages

from inspections.forms import InspectionCreateForm, InspectionUpdateForm
from inspections.models import Inspection


def inspections_list_view(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        form = AuthenticationForm(request, data=request.POST or None)
        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            return redirect('inspections:inspections-list')

        context = {
            'form': form,
            'page_title': 'Login',
        }
        return render(request, '../templates/inspections/inspections_list.html', context)

    inspections = Inspection.objects.order_by('-inspection_date')

    context = {
        'inspections': inspections,
    }

    return render(request, 'inspections/inspections_list.html', context)


class InspectionCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Inspection
    form_class = InspectionCreateForm
    permission_required = 'inspections.add_inspection'

    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        response = super().form_valid(form)
        messages.success(self.request, "Inspection log successfully created!")
        return response

    def get_success_url(self):
        return reverse('inspections:inspections-list', kwargs={'pk': self.request.user.pk})


class InspectionUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Inspection
    form_class = InspectionUpdateForm
    permission_required = 'inspections.change_inspection'

    def get_success_url(self):
        return reverse('inspections:inspections-list', kwargs={'pk': self.request.user.pk})


class InspectionDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Inspection
    permission_required = 'inspections.delete_inspection'
    success_url = reverse_lazy('inspections:inspections-list')
