from django import forms
from .models import Task, Event

class TaskForm(forms.ModelForm):
    """
    Form to create and update Task instances.
    Excludes 'created_by' as it will be set automatically in the view.
    """
    class Meta:
        model = Task
        fields = ['title', 'description', 'assigned_to', 'document', 'due_date']
        widgets = {
            'due_date': forms.DateInput(attrs={'type': 'date'}),
        }


class EventForm(forms.ModelForm):
    """
    Form to create and update Event instances.
    Excludes 'created_by' as it will be set automatically in the view.
    """
    class Meta:
        model = Event
        fields = ['title', 'description', 'date']
        widgets = {
            'date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
