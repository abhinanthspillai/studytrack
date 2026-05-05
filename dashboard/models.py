from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

class Subject(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='subjects', null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon_type = models.CharField(max_length=50, default='book') # For UI icons
    
    def __str__(self):
        return self.name

    @property
    def progress_percentage(self):
        total_items = self.topics.count() + self.subtasks.count()
        if total_items == 0:
            return 0
        completed_items = self.topics.filter(is_completed=True).count() + self.subtasks.filter(is_completed=True).count()
        return int((completed_items / total_items) * 100)

class Topic(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='topics')
    title = models.CharField(max_length=200)
    scheduled_date = models.DateField()
    progress = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.progress == 100:
            self.is_completed = True
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.subject.name})"

class SubTask(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='subtasks')
    title = models.CharField(max_length=200)
    date = models.DateField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.subject.name}"
