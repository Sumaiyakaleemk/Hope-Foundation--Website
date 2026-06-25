from django.urls import path
from django.views.generic.base import RedirectView
from . import views

urlpatterns = [
    # legacy filename for registration page
    path('registration.html', views.registration_view, name='registration'),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    # compatibility: serve about page for legacy about.html requests
    path('about.html', views.about),
    path('whatwedo/', views.whatwedo, name='whatwedo'),
    # compatibility: serve whatwedo page for legacy whatwedo.html requests
    path('whatwedo.html', views.whatwedo),
    path('internship/', views.internship, name='internship'),
    # legacy static filenames: redirect to canonical courses page
    path('internship.html', RedirectView.as_view(url='/courses/', permanent=False)),
    path('whatwedo/internship.html', RedirectView.as_view(url='/courses/', permanent=False)),
    # Registration endpoints (legacy pre_register removed; use registration_view)
    path('pre_register/', views.registration_view, name='pre_register'),
    # Legacy PHP endpoint compatibility (some old forms post to pre_register/register.php)
    path('pre_register/register.php', views.registration_view),
    # alias for a dedicated register page
    path('register/', views.registration_view, name='register'),
    path('courses/', views.courses_view, name='courses'),
    # compatibility route for users who try the old static filename
    path('courses.html', views.courses_view),
    # compatibility route for legacy index.html requests
    path('index.html', views.home),
    # legacy nested path: redirect /donate/contact.html -> /contact/
    path('donate/contact.html', RedirectView.as_view(url='/contact/', permanent=False)),
    path('donate/', views.donate, name='donate'),
    # legacy nested path: redirect /gallery/donation.html -> /donate/
    path('gallery/donation.html', RedirectView.as_view(url='/donate/', permanent=False)),
    path('gallery/', views.gallery, name='gallery'),
    # Event detail pages
    path('gallery/education-drive/', views.education_drive, name='education_drive'),
    path('gallery/health-camp/', views.health_camp, name='health_camp'),
    path('gallery/clean-up-drive/', views.clean_up_drive, name='clean_up_drive'),
    path('gallery/women-workshop/', views.women_workshop, name='women_workshop'),
    path('gallery/tree-plantation/', views.tree_plantation, name='tree_plantation'),
    path('gallery/fundraising-gala/', views.fundraising_gala, name='fundraising_gala'),
    # legacy nested path: redirect /contact/login.html -> /register/
    path('contact/login.html', RedirectView.as_view(url='/register/', permanent=False)),
    # legacy nested path: redirect /contact/gallery.html -> /gallery/
    path('contact/gallery.html', RedirectView.as_view(url='/gallery/', permanent=False)),
    # legacy nested path: redirect /login/signup.html -> /register/
    path('login/signup.html', RedirectView.as_view(url='/register/', permanent=False)),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout_view, name='logout'),
    path('api/submit-feedback/', views.submit_feedback, name='submit_feedback'),
]
