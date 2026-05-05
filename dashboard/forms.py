from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .models import Topic, Subject, SubTask

class CustomAuthenticationForm(AuthenticationForm):
    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            user = User.objects.filter(username=username).first()
            if not user:
                raise forms.ValidationError("Username does not exist.", code='invalid_username')
            
            self.user_cache = authenticate(self.request, username=username, password=password)
            if self.user_cache is None:
                raise forms.ValidationError("Incorrect password. Please try again.", code='invalid_password')
            else:
                self.confirm_login_allowed(self.user_cache)
        return self.cleaned_data

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['subject', 'title', 'scheduled_date']
        widgets = {
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Memory Management'}),
            'scheduled_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'description', 'icon_type']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Computer Networks'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Brief overview...'}),
            'icon_type': forms.Select(attrs={'class': 'form-select'}, choices=[
                ('book', 'Book'), ('code-slash', 'Code'), ('cpu', 'Hardware'),
                ('calculator', 'Math'), ('translate', 'Language'), ('flask', 'Science')
            ]),
        }

class SubTaskForm(forms.ModelForm):
    class Meta:
        model = SubTask
        fields = ['subject', 'title', 'date']
        widgets = {
            'subject': forms.Select(attrs={'class': 'form-select'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. Read Chapter 1'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
