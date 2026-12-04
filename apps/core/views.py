from django.db.models import Q
from django.utils import timezone
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.content.models import (
    Testimonial, Achievement, WorkStep, FAQ, Package, Brand, SpecialAdvert
)
from apps.services.models import Service
from apps.portfolio.models import Project
from apps.videos.models import Video


def home(request):

    services = Service.objects.filter(is_active=True)

    projects = Project.objects.filter(
        is_active=True
    ).order_by('-is_featured', '-created_at')[:6]

    videos = Video.objects.filter(
        is_active=True
    ).order_by('-is_featured', '-created_at')[:6]

    testimonials = Testimonial.objects.filter(is_active=True)[:3]
    achievements = Achievement.objects.filter(is_active=True)
    work_steps = WorkStep.objects.filter(is_active=True)
    faqs = FAQ.objects.filter(is_active=True)
    packages = Package.objects.filter(is_active=True)
    brands = Brand.objects.filter(is_active=True)

    advert = SpecialAdvert.objects.filter(
        is_active=True
    ).filter(
        Q(ends_on__isnull=True) | Q(ends_on__gte=timezone.localdate())
    ).first()

    context = {
        'services': services,
        'projects': projects,
        'videos': videos,
        'testimonials': testimonials,
        'achievements': achievements,
        'work_steps': work_steps,
        'faqs': faqs,
        'packages': packages,
        'brands': brands,
        'advert': advert,
        'feedback_status': request.GET.get('feedback', ''),
    }

    return render(request, 'home.html', context)


@require_POST
def submit_feedback(request):
    back = reverse('home')

    # Hidden spam trap: real visitors never fill this in
    if request.POST.get('website'):
        return redirect(f'{back}?feedback=sent#feedback')

    name = request.POST.get('name', '').strip()[:150]
    role = request.POST.get('role', '').strip()[:150]
    message = request.POST.get('message', '').strip()[:600]

    try:
        rating = int(request.POST.get('rating', 0))
    except ValueError:
        rating = 0

    if name and message and 1 <= rating <= 5:
        Testimonial.objects.create(
            name=name,
            role=role,
            message=message,
            rating=rating,
            is_active=False,   # hidden until you approve it in admin
        )
        return redirect(f'{back}?feedback=sent#feedback')

    return redirect(f'{back}?feedback=error#feedback')