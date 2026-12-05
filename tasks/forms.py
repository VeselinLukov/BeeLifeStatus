from django import forms

from tasks.models import Task


class TasksBaseForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'

        labels = {
            'task_title': "Task title",
            'task_description': "Task description",
            'deadline': "Deadline",
            'task_status': "Task status",
            'inspection': "Inspection"
        }

        widgets = {
            'task_title': forms.TextInput(attrs={'placeholder': 'Insert task title'}),
            'task_description': forms.Textarea(attrs={
                'placeholder': 'Insert task description'
            }),
            'deadline': forms.SelectDateWidget(),
            'task_status': forms.Select(),
            'inspection': forms.SelectMultiple(),
        }

        error_messages = {
            'task_title': {
                'unique': 'Task title should be unique!',
            }
        }


class TasksCreateForm(TasksBaseForm):
    class Meta(TasksBaseForm.Meta):
        help_texts = {
            'task_title': "Write unique task title",
            'task_description': "Add task description (optional)",
            'deadline': "Choose deadline date",
            'task_status': "Choose task status",
            'inspection': "Choose inspection to which task should be recorded"
        }


class TasksUpdateForm(TasksBaseForm):
    class Meta(TasksBaseForm.Meta):

        widgets = {
            'task_title': forms.TextInput(attrs={
                'placeholder': 'Insert task title',
                'disabled': 'disabled',
            }),
            'task_description': forms.Textarea(attrs={
                'placeholder': 'Insert task description'
            }),
            'deadline': forms.SelectDateWidget(),
            'task_status': forms.Select(),
            'inspection': forms.SelectMultiple(),
        }

        help_texts = {
            'task_title': "You can't change your task title",
            'task_description': "Add task description (optional)",
            'deadline': "Choose deadline date",
            'task_status': "Choose task status",
            'inspection': "Choose inspection to which task should be recorded",
        }

        # def __init__(self, *args, **kwargs):
        #     super().__init__(*args, **kwargs)
        #
        #     self.fields['task_title'].disabled = True


class SearchForm(forms.Form):
    query = forms.CharField(
        max_length=100,
    )
