from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, UpdateView, DeleteView

from tasks.forms import SearchForm, TasksCreateForm, TasksUpdateForm
from tasks.models import Task


def tasks_list_view(request: HttpRequest) -> HttpResponse:
    if not request.user.is_authenticated:
        form = AuthenticationForm(request, data=request.POST or None)
        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            return redirect('tasks:tasks-list')

        context = {
            'form': form,
            'page_title': 'Login',
        }
        return render(request, '../templates/tasks/tasks_list.html', context)

    tasks = Task.objects.all().prefetch_related('inspection').order_by('deadline')
    search_form = SearchForm(request.GET or None)

    if request.GET and search_form.is_valid():
        tasks = tasks.filter(task_title__icontains=search_form.cleaned_data['query'])

    context = {
        'tasks': tasks,
        'search_form': search_form,
    }
    return render(request, 'tasks/tasks_list.html', context)


class TasksCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Task
    form_class = TasksCreateForm
    permission_required = 'tasks.add_task'

    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        response = super().form_valid(form)
        messages.success(self.request, "Task successfully created!")
        return response

    def get_success_url(self):
        return reverse('tasks:tasks-list', kwargs={'pk': self.request.user.pk})


class TasksUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Task
    form_class = TasksUpdateForm
    permission_required = 'tasks.change_task'

    def get_success_url(self):
        return reverse('tasks:tasks-list', kwargs={'pk': self.request.user.pk})


class TasksDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Task
    permission_required = 'tasks.delete_task'
    success_url = reverse_lazy('tasks:tasks-list')
