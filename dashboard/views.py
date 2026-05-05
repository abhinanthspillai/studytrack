from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import User
from .models import Subject, Topic, SubTask
from .forms import TopicForm, SubTaskForm, SubjectForm, CustomAuthenticationForm

class CustomLoginView(LoginView):
    form_class = CustomAuthenticationForm
    template_name = 'registration/login.html'

    def get_success_url(self):
        if self.request.user.is_staff:
            return reverse_lazy('admin-dashboard')
        return super().get_success_url()

class AdminDashboardView(LoginRequiredMixin, ListView):
    model = User
    template_name = 'dashboard/admin_dashboard.html'
    context_object_name = 'students'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_staff:
            from django.shortcuts import redirect
            return redirect('dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        # Exclude staff and superusers from the student list
        return User.objects.filter(is_staff=False, is_superuser=False).prefetch_related('subjects', 'subjects__topics')

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class DashboardView(LoginRequiredMixin, ListView):
    model = Subject
    template_name = 'dashboard/list.html'
    context_object_name = 'subjects'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_staff:
            return redirect('admin-dashboard')
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return Subject.objects.filter(user=self.request.user).annotate(avg_progress=Avg('topics__progress'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Combine topics and subtasks scheduled for today
        context['daily_topics'] = Topic.objects.filter(
            subject__user=self.request.user,
            scheduled_date=timezone.now().date(),
            is_completed=False
        ).select_related('subject')
        
        context['daily_subtasks'] = SubTask.objects.filter(
            subject__user=self.request.user,
            date=timezone.now().date(),
            is_completed=False
        ).select_related('subject')
        
        context['form'] = TopicForm()
        context['subtask_form'] = SubTaskForm()
        context['subject_form'] = SubjectForm()
        return context

class SubjectDetailView(LoginRequiredMixin, DetailView):
    model = Subject
    template_name = 'dashboard/subject_detail.html'
    context_object_name = 'subject'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['topics'] = self.object.topics.all().order_by('-scheduled_date')
        context['subtasks'] = self.object.subtasks.all().order_by('-date')
        return context

class SubjectCreateView(LoginRequiredMixin, CreateView):
    model = Subject
    form_class = SubjectForm
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class TopicDetailView(LoginRequiredMixin, DetailView):
    model = Topic
    template_name = 'dashboard/detail.html'

class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    form_class = TopicForm
    template_name = 'dashboard/form.html'
    success_url = reverse_lazy('dashboard')

    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        form.fields['subject'].queryset = Subject.objects.filter(user=self.request.user)
        return form

class TopicUpdateView(LoginRequiredMixin, UpdateView):
    model = Topic
    form_class = TopicForm
    template_name = 'dashboard/form.html'
    success_url = reverse_lazy('dashboard')

class TopicDeleteView(LoginRequiredMixin, DeleteView):
    model = Topic
    template_name = 'dashboard/delete_confirm.html'
    success_url = reverse_lazy('dashboard')

class SubTaskCreateView(LoginRequiredMixin, CreateView):
    model = SubTask
    form_class = SubTaskForm
    template_name = 'dashboard/form.html'
    success_url = reverse_lazy('dashboard')

    def get_form(self, *args, **kwargs):
        form = super().get_form(*args, **kwargs)
        form.fields['subject'].queryset = Subject.objects.filter(user=self.request.user)
        return form

class SubTaskCompleteView(LoginRequiredMixin, UpdateView):
    model = SubTask
    fields = ['is_completed']
    success_url = reverse_lazy('dashboard')

    def post(self, request, *args, **kwargs):
        subtask = self.get_object()
        subtask.is_completed = not subtask.is_completed
        subtask.save()
        from django.http import HttpResponseRedirect
        return HttpResponseRedirect(self.request.META.get('HTTP_REFERER', self.success_url))
