
from django.shortcuts import render
from apps.services.models import Service
from apps.portfolio.models import Project


def home(request):

    services = Service.objects.filter(
        is_active=True
    )

    projects = Project.objects.filter(
        is_active=True
    ).order_by('-is_featured', '-created_at')[:6]

    context = {
        'services': services,
        'projects': projects,
    }

    return render(request, 'home.html', context)
