from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Subject, Topic, SubTask

# Unregister the default User admin
admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'get_subject_count', 'get_topic_count', 'last_login', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    
    def get_subject_count(self, obj):
        return obj.subjects.count()
    get_subject_count.short_description = 'Subjects'

    def get_topic_count(self, obj):
        return Topic.objects.filter(subject__user=obj).count()
    get_topic_count.short_description = 'Topics'

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'icon_type')
    list_filter = ('user',)
    search_fields = ('name',)

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'scheduled_date', 'progress', 'is_completed')
    list_filter = ('subject', 'is_completed', 'scheduled_date')
    search_fields = ('title',)

@admin.register(SubTask)
class SubTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'date', 'is_completed')
    list_filter = ('subject', 'is_completed', 'date')
    search_fields = ('title',)
