from django.conf import settings
from django.urls import reverse
from .models import Page
def site_settings(request):
    return {
        "SITE_NAME": settings.SITE_NAME,
        "CONTACT_EMAIL": settings.CONTACT_EMAIL,
        "CONTACT_PHONE": settings.CONTACT_PHONE,
        "DONATIONS_ENABLED": settings.DONATIONS_ENABLED,
        "DONATION_INFO_URL": settings.DONATION_INFO_URL,
        "MENU_PAGES": Page.objects.filter(show_in_menu=True),
        "links": [("⌂ Home", reverse("home")), ("कैलेंडर / उर्स", reverse("events")), ("Digital Library", reverse("library")), ("Gallery", reverse("gallery")), ("Live", reverse("live")), ("Contact", reverse("contact"))],
    }

