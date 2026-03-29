from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.core.exceptions import PermissionDenied

class RestrictDomainAdapter(DefaultSocialAccountAdapter):
    def is_open_for_signup(self, request, sociallogin):
        # We allow signup if the email domain matches
        return True

    def pre_social_login(self, request, sociallogin):
        # This method is called before a social login is processed
        email = sociallogin.account.extra_data.get('email', '')
        # List of allowed domains
        allowed_domains = ['@tetsocollege.edu.in', '@tetsocollege.edu.org']
        
        if not any(email.endswith(domain) for domain in allowed_domains):
            # If the domain is not allowed, deny permission
            raise PermissionDenied(f"Access Denied: Only {', '.join(allowed_domains)} accounts are permitted.")
