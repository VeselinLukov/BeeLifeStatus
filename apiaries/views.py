from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView

from apiaries.forms import ApiaryCreateForm, ApiaryUpdateForm
from apiaries.models import Apiary


def home_view(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        form = AuthenticationForm(request, data=request.POST or None)
        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            return redirect('apiaries:home-page')

        context = {
            'form': form,
            'page_title': 'Login',
        }
        return render(request, '../templates/common/home.html', context)
    total_apiaries_count = Apiary.objects.count()
    apiaries = Apiary.objects.order_by('-created_at')

    context = {
        'total_apiaries_count': total_apiaries_count,
        'apiaries': apiaries,
        'page_title': 'Home',
    }

    return render(request, '../templates/common/home.html', context)


class ApiaryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Apiary
    form_class = ApiaryCreateForm
    permission_required = 'apiaries.add_apiary'

    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        response = super().form_valid(form)
        messages.success(self.request, "Apiary successfully created.")
        return response

    def get_success_url(self):
        return reverse('apiaries:home-page', kwargs={'pk': self.request.user.pk})


class ApiaryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Apiary
    form_class = ApiaryUpdateForm
    permission_required = 'apiaries.change_apiary'

    def get_success_url(self):
        return reverse('apiaries:home-page', kwargs={'pk': self.request.user.pk})


class ApiaryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Apiary
    permission_required = 'apiaries.delete_apiary'
    success_url = reverse_lazy('apiaries:home-page')
