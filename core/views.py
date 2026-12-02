from django.http import HttpResponse


def index(request):
    """Render simple Hello World index response."""
    return HttpResponse("Hello World")
