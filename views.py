from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.views.decorators.csrf import csrf_exempt
from .models import Course, Placement, AlumniFeedback, JobPosting, SignupRecord


def home(request):
    """Serve the index for authenticated users; send anonymous visitors to registration.

    The registration gate middleware already enforces onboarding, but making the root
    explicitly redirect ensures the first page a new visitor sees is the registration
    form (good UX and consistent with your request).
    """
    user = getattr(request, 'user', None)
    if not user or not user.is_authenticated:
        # Show the registration page first for anonymous visitors
        return redirect('register')
    
    # Double-check that authenticated user has completed registration gate
    try:
        profile = getattr(user, 'userprofile', None)
        if not profile or not profile.has_completed_gate:
            return redirect('register')
    except Exception:
        pass
    
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def donate(request):
    return render(request, 'donation.html')


def gallery(request):
    return render(request, 'gallery.html')


def education_drive(request):
    return render(request, 'education_drive.html')


def health_camp(request):
    return render(request, 'health_camp.html')


def clean_up_drive(request):
    return render(request, 'clean_up_drive.html')


def women_workshop(request):
    return render(request, 'women_workshop.html')


def tree_plantation(request):
    return render(request, 'tree_plantation.html')


def fundraising_gala(request):
    return render(request, 'fundraising_gala.html')


def internship(request):
    """Render the internship page instead of redirecting to courses.

    Previously this view redirected to the courses page. The internship
    template exists at `HopeSpark/templates/internship.html` so render it
    directly so the page is linked and accessible at /internship/.
    """
    return render(request, 'internship.html')


def courses_view(request):
    """Display courses, placements, feedback and job postings."""
    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'add_feedback':
            name = request.POST.get('student_name')
            course_id = request.POST.get('course')
            feedback = request.POST.get('feedback')
            course = Course.objects.filter(id=course_id).first() if course_id else None
            if name and feedback:
                AlumniFeedback.objects.create(student_name=name, course=course, feedback=feedback)
                messages.success(request, 'Thank you — feedback recorded.')
            else:
                messages.error(request, 'Please provide name and feedback.')
            return redirect('courses')

        if form_type == 'add_placement':
            name = request.POST.get('student_name')
            course_id = request.POST.get('course')
            company = request.POST.get('company')
            year = request.POST.get('year')
            course = Course.objects.filter(id=course_id).first() if course_id else None
            try:
                year_val = int(year)
            except (TypeError, ValueError):
                year_val = None
            if name and company and year_val:
                Placement.objects.create(student_name=name, course=course, company=company, year=year_val)
                messages.success(request, 'Placement record saved.')
            else:
                messages.error(request, 'Please provide name, company and year.')
            return redirect('courses')

        if form_type == 'add_job':
            title = request.POST.get('title')
            company = request.POST.get('company')
            location = request.POST.get('location')
            description = request.POST.get('description')
            apply_link = request.POST.get('apply_link')
            if title and company:
                JobPosting.objects.create(
                    title=title,
                    company=company,
                    location=location or '',
                    description=description or '',
                    apply_link=apply_link or ''
                )
                messages.success(request, 'Job posted successfully.')
            else:
                messages.error(request, 'Please provide job title and company.')
            return redirect('courses')

    courses = Course.objects.all()
    placements = Placement.objects.order_by('-year')[:20]
    feedbacks = AlumniFeedback.objects.order_by('-created_at')[:20]
    jobs = JobPosting.objects.order_by('-created_at')[:20]

    context = {
        'courses': courses,
        'placements': placements,
        'feedbacks': feedbacks,
        'jobs': jobs,
    }
    return render(request, 'courses.html', context)


def whatwedo(request):
    return render(request, 'whatwedo.html')


def registration_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        contact_number = request.POST.get('contact_number')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        if not username or not password:
            messages.error(request, 'Please provide a username and password.')
            return render(request, 'registration.html')

        if password != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'registration.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'registration.html')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        SignupRecord.objects.create(
            user=user,
            users=f"{username} ({email}) - registration_view"
        )
        try:
            profile = user.userprofile
        except Exception:
            from .models import UserProfile
            profile = UserProfile.objects.create(user=user)
        profile.contact_number = contact_number
        profile.has_completed_gate = True
        from django.utils import timezone
        profile.completed_at = timezone.now()
        profile.save()
        login(request, user)
        messages.success(request, f'Welcome, {username}! Registration successful.')
        return redirect('home')

    return render(request, 'registration.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out')
    return redirect('home')


def submit_feedback(request):
    """API endpoint to save alumni feedback via AJAX."""
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            rating = data.get('rating', 0)
            message = data.get('message', '').strip()
            
            if not name or not email or not message or rating == 0:
                return HttpResponse(json.dumps({'success': False, 'error': 'All fields required'}), 
                                  content_type='application/json', status=400)
            
            # Save feedback to database
            AlumniFeedback.objects.create(
                student_name=name,
                feedback=f"Rating: {rating}/5\n\nFeedback: {message}",
                course=None
            )
            
            return HttpResponse(json.dumps({'success': True, 'message': 'Feedback saved successfully'}), 
                              content_type='application/json')
        except Exception as e:
            return HttpResponse(json.dumps({'success': False, 'error': str(e)}), 
                              content_type='application/json', status=500)
    
    return HttpResponse(json.dumps({'success': False, 'error': 'Invalid request'}), 
                       content_type='application/json', status=400)
