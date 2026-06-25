from django.db import models
from django.conf import settings
from django.dispatch import receiver
from django.db.models.signals import post_save


class Course(models.Model):
	title = models.CharField(max_length=200)
	short_description = models.TextField(blank=True)
	duration_weeks = models.PositiveIntegerField(default=4)

	def __str__(self):
		return self.title


class Placement(models.Model):
	student_name = models.CharField(max_length=200)
	course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
	company = models.CharField(max_length=200)
	year = models.PositiveIntegerField()

	def __str__(self):
		return f"{self.student_name} @ {self.company} ({self.year})"


class AlumniFeedback(models.Model):
	student_name = models.CharField(max_length=200)
	course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
	feedback = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Feedback by {self.student_name}"


class JobPosting(models.Model):
	title = models.CharField(max_length=200)
	company = models.CharField(max_length=200)
	location = models.CharField(max_length=200, blank=True)
	description = models.TextField(blank=True)
	apply_link = models.URLField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.title} @ {self.company}"


class UserProfile(models.Model):
	"""Simple profile to persist onboarding / pre-registration completion."""
	user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='userprofile')
	contact_number = models.CharField(max_length=20, blank=True, null=True)
	has_completed_gate = models.BooleanField(default=False)
	completed_at = models.DateTimeField(null=True, blank=True)

	def __str__(self):
		return f"Profile for {self.user!s} (completed={self.has_completed_gate})"


class SignupRecord(models.Model):
	"""Audit trail of user registrations capturing the submitted details."""
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='signup_records')
	users = models.CharField(max_length=255)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"SignupRecord for {self.users} @ {self.created_at:%Y-%m-%d %H:%M:%S}"


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def ensure_user_profile(sender, instance, created, **kwargs):
	"""Automatically create a UserProfile when a User is created."""
	if created:
		UserProfile.objects.create(user=instance)
