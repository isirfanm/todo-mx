from django.contrib import admin

from core.models import Todo, UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    model = UserProfile
    list_display = ('username', 'email')


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    model = Todo
    list_display = ('title', 'is_completed', 'user')
    list_filter = ('is_completed',)
    search_fields = ('title',)
    list_per_page = 10
    ordering = ('title',)
