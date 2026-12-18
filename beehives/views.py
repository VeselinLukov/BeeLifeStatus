from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView

from beehives.forms import BeehiveCreateForm, BeehiveUpdateForm
from beehives.models import Beehive


def beehives_list_view(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        form = AuthenticationForm(request, data=request.POST or None)
        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            return redirect('beehives:beehives-list')

        context = {
            'form': form,
            'page_title': 'Login',
        }
        return render(request, '../templates/beehives/beehives_list.html', context)

    beehives = Beehive.objects.order_by('-installation_date')

    context = {
        'beehives': beehives,
    }

    return render(request, 'beehives/beehives_list.html', context)


class BeehiveCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Beehive
    form_class = BeehiveCreateForm
    permission_required = 'beehives.add_beehive'

    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        response = super().form_valid(form)
        messages.success(self.request, "Beehive successfully created.")
        return response

    def get_success_url(self):
        return reverse('beehives:beehives-list', kwargs={'pk': self.request.user.pk})


class BeehiveUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Beehive
    form_class = BeehiveUpdateForm
    permission_required = 'beehives.change_beehive'

    def get_success_url(self):
        return reverse('beehives:beehives-list', kwargs={'pk': self.request.user.pk})


class BeehiveDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Beehive
    permission_required = 'beehives.delete_beehive'
    success_url = reverse_lazy('beehives:beehives-list')
