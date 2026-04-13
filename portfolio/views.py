from django.shortcuts import render, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from .models import Service, Skill, About, Contact, Gallery, Publication

def home(request):
    """Home page view"""
    featured_services = Service.objects.filter(is_featured=True)[:3]
    skills = Skill.objects.all()
    about = About.objects.first()
    
    context = {
        'featured_services': featured_services,
        'skills': skills,
        'about': about,
    }
    return render(request, 'home.html', context)


def services(request):
    """Services list view"""
    services = Service.objects.all()
    
    context = {
        'services': services,
    }
    return render(request, 'projects.html', context)


def service_detail(request, pk):
    """Service detail view"""
    service = Service.objects.get(pk=pk)
    
    context = {
        'service': service,
    }
    return render(request, 'project_detail.html', context)


def about(request):
    """About page view"""
    about = About.objects.first()
    skills = Skill.objects.all()
    
    context = {
        'about': about,
        'skills': skills,
    }
    return render(request, 'about.html', context)


def contact(request):
    """Contact page view"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        
        messages.success(request, 'Thank you! Your message has been sent successfully.')
        return redirect('contact')
    
    about = About.objects.first()
    context = {
        'about': about,
    }
    return render(request, 'contact.html', context)


def gallery(request):
    """Gallery page view"""
    gallery_items = Gallery.objects.all()
    about = About.objects.first()

    context = {
        'gallery_items': gallery_items,
        'about': about,
    }
    return render(request, 'gallery.html', context)


def publications(request):
    """Publications list view"""
    publications_qs = Publication.objects.all()
    about = About.objects.first()

    context = {
        'publications': publications_qs,
        'about': about,
    }
    return render(request, 'publications.html', context)
