from django.contrib import admin
from .models import Course, Placement, AlumniFeedback, JobPosting
from .models import UserProfile, SignupRecord


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
	list_display = ('title', 'duration_weeks')


@admin.register(Placement)
class PlacementAdmin(admin.ModelAdmin):
	list_display = ('student_name', 'course', 'company', 'year')
	list_filter = ('year', 'company')


@admin.register(AlumniFeedback)
class AlumniFeedbackAdmin(admin.ModelAdmin):
	list_display = ('student_name', 'course', 'created_at')
	readonly_fields = ('created_at',)


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
	list_display = ('title', 'company', 'location', 'created_at')
	readonly_fields = ('created_at',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
	list_display = ('user', 'has_completed_gate', 'completed_at')
	list_filter = ('has_completed_gate',)


@admin.register(SignupRecord)
class SignupRecordAdmin(admin.ModelAdmin):
	list_display = ('users', 'created_at')
	readonly_fields = ('created_at', 'users')
