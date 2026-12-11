from django.conf import settings


def demo_context(request):
    if settings.DEMO_MODE:
        return {
            'demo_mode': True,
            'demo_nick': settings.DEMO_USER_NICK,
            'demo_password': settings.DEMO_USER_PASSWORD,
        }
    return {'demo_mode': False}
