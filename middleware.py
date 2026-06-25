from django.shortcuts import redirect
from django.conf import settings


class RegistrationGateMiddleware:
    """Middleware that forces anonymous visitors to a pre-registration page.

    - Allows access to static/media/admin/login/signup/pre_register paths.
    - If the user is authenticated, the request proceeds normally.
    - Otherwise, redirects to the `pre_register` named URL.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path

        # Allow common public paths: static files, media, admin
        allowed_prefixes = [
            getattr(settings, 'STATIC_URL', '/static/'),
            '/media/',
            '/admin/',
            '/favicon.ico',
            '/robots.txt',
            '/sitemap.xml',
        ]

        for p in allowed_prefixes:
            if path.startswith(p):
                return self.get_response(request)

        # Allow views that are part of onboarding (login/register/signup)
        # These pages should be accessible without authentication
        onboarding_paths = [
            '/pre_register', '/pre_register/', '/register', '/register/',
            '/accounts', '/registration.html',  # legacy path
            '/gallery', '/gallery/'
        ]
        for p in onboarding_paths:
            if path.startswith(p):
                return self.get_response(request)

        # Check if user is authenticated
        user = getattr(request, 'user', None)
        if user and user.is_authenticated:
            try:
                profile = getattr(user, 'userprofile', None)
                if profile and profile.has_completed_gate:
                    # User is authenticated and has completed registration - allow access
                    return self.get_response(request)
                # User is authenticated but hasn't completed gate - redirect to registration
                if not path.startswith('/register'):
                    return redirect('register')
            except Exception:
                # If there's an error checking profile, still allow if authenticated
                return self.get_response(request)

        # For ALL other paths (including root '/'), redirect anonymous visitors to registration
        # This ensures registration page is ALWAYS shown first for new visitors
        return redirect('register')
