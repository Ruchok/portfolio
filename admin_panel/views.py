from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.db.models import Q
from django.core.paginator import Paginator
from portfolio.models import Service, Skill, About, Contact
from django.contrib import messages
import json

# Authentication Views
def admin_login(request):
    """Custom admin login page"""
    if request.user.is_authenticated:
        return redirect('admin:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('admin:dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'admin_panel/login.html')


def admin_logout(request):
    """Custom admin logout"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('admin:login')


# Decorator for admin access
def admin_required(view_func):
    """Decorator to require admin/staff access"""
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            return redirect('admin:login')
        return view_func(request, *args, **kwargs)
    return wrapper


# Dashboard View
@admin_required
def dashboard(request):
    """Admin dashboard with statistics"""
    context = {
        'total_services': Service.objects.count(),
        'featured_services': Service.objects.filter(is_featured=True).count(),
        'total_skills': Skill.objects.count(),
        'unread_messages': Contact.objects.filter(is_read=False).count(),
        'total_messages': Contact.objects.count(),
        'recent_services': Service.objects.all()[:5],
        'recent_messages': Contact.objects.all()[:5],
    }
    return render(request, 'admin_panel/dashboard.html', context)


# Service Management Views
@admin_required
def services_list(request):
    """List all services with search and filter"""
    services = Service.objects.all().order_by('-created_at')
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        services = services.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query) |
            Q(technologies__icontains=search_query)
        )
    
    # Filter by featured
    featured_filter = request.GET.get('featured', '')
    if featured_filter == 'true':
        services = services.filter(is_featured=True)
    elif featured_filter == 'false':
        services = services.filter(is_featured=False)
    
    # Pagination
    paginator = Paginator(services, 10)
    page_number = request.GET.get('page')
    services_page = paginator.get_page(page_number)
    
    context = {
        'services': services_page,
        'search_query': search_query,
        'featured_filter': featured_filter,
        'total_count': paginator.count,
    }
    return render(request, 'admin_panel/projects/list.html', context)


@admin_required
def service_create(request):
    """Create new service"""
    if request.method == 'POST':
        try:
            service = Service.objects.create(
                title=request.POST.get('title'),
                description=request.POST.get('description'),
                technologies=request.POST.get('technologies'),
                project_url=request.POST.get('project_url') or None,
                github_url=request.POST.get('github_url') or None,
                is_featured=request.POST.get('is_featured') == 'on',
            )
            
            # Handle image upload
            if 'image' in request.FILES:
                service.image = request.FILES['image']
                service.save()
            
            messages.success(request, f'Service "{service.title}" created successfully!')
            return redirect('admin:services_list')
        except Exception as e:
            messages.error(request, f'Error creating service: {str(e)}')
    
    return render(request, 'admin_panel/projects/form.html', {'action': 'Create'})


@admin_required
def service_edit(request, pk):
    """Edit existing service"""
    service = get_object_or_404(Service, pk=pk)
    
    if request.method == 'POST':
        try:
            service.title = request.POST.get('title')
            service.description = request.POST.get('description')
            service.technologies = request.POST.get('technologies')
            service.project_url = request.POST.get('project_url') or None
            service.github_url = request.POST.get('github_url') or None
            service.is_featured = request.POST.get('is_featured') == 'on'
            
            # Handle image upload
            if 'image' in request.FILES:
                service.image = request.FILES['image']
            
            service.save()
            messages.success(request, f'Service "{service.title}" updated successfully!')
            return redirect('admin:services_list')
        except Exception as e:
            messages.error(request, f'Error updating service: {str(e)}')
    
    context = {'service': service, 'action': 'Edit'}
    return render(request, 'admin_panel/projects/form.html', context)


@admin_required
def service_delete(request, pk):
    """Delete service"""
    service = get_object_or_404(Service, pk=pk)
    
    if request.method == 'POST':
        title = service.title
        service.delete()
        messages.success(request, f'Service "{title}" deleted successfully!')
        return redirect('admin:services_list')
    
    context = {'service': service}
    return render(request, 'admin_panel/projects/delete_confirm.html', context)


# Skill Management Views
@admin_required
def skills_list(request):
    """List all skills"""
    skills = Skill.objects.all().order_by('category', '-proficiency')
    
    # Filter by category
    category_filter = request.GET.get('category', '')
    if category_filter:
        skills = skills.filter(category=category_filter)
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        skills = skills.filter(name__icontains=search_query)
    
    # Group by category for display
    categories = {}
    for skill in skills:
        if skill.category not in categories:
            categories[skill.category] = []
        categories[skill.category].append(skill)
    
    context = {
        'skills': skills,
        'categories': categories,
        'category_filter': category_filter,
        'search_query': search_query,
        'category_choices': Skill._meta.get_field('category').choices,
    }
    return render(request, 'admin_panel/skills/list.html', context)


@admin_required
def skill_create(request):
    """Create new skill"""
    if request.method == 'POST':
        try:
            Skill.objects.create(
                name=request.POST.get('name'),
                category=request.POST.get('category'),
                proficiency=int(request.POST.get('proficiency')),
            )
            messages.success(request, 'Skill created successfully!')
            return redirect('admin:skills_list')
        except Exception as e:
            messages.error(request, f'Error creating skill: {str(e)}')
    
    context = {
        'action': 'Create',
        'category_choices': Skill._meta.get_field('category').choices,
        'proficiency_choices': Skill._meta.get_field('proficiency').choices,
    }
    return render(request, 'admin_panel/skills/form.html', context)


@admin_required
def skill_edit(request, pk):
    """Edit skill"""
    skill = get_object_or_404(Skill, pk=pk)
    
    if request.method == 'POST':
        try:
            skill.name = request.POST.get('name')
            skill.category = request.POST.get('category')
            skill.proficiency = int(request.POST.get('proficiency'))
            skill.save()
            messages.success(request, 'Skill updated successfully!')
            return redirect('admin:skills_list')
        except Exception as e:
            messages.error(request, f'Error updating skill: {str(e)}')
    
    context = {
        'skill': skill,
        'action': 'Edit',
        'category_choices': Skill._meta.get_field('category').choices,
        'proficiency_choices': Skill._meta.get_field('proficiency').choices,
    }
    return render(request, 'admin_panel/skills/form.html', context)


@admin_required
def skill_delete(request, pk):
    """Delete skill"""
    skill = get_object_or_404(Skill, pk=pk)
    
    if request.method == 'POST':
        name = skill.name
        skill.delete()
        messages.success(request, f'Skill "{name}" deleted successfully!')
        return redirect('admin:skills_list')
    
    context = {'skill': skill}
    return render(request, 'admin_panel/skills/delete_confirm.html', context)


# About/Profile Management
@admin_required
def about_edit(request):
    """Edit about/profile information"""
    about = About.objects.first()
    
    if request.method == 'POST':
        if not about:
            about = About()
        
        try:
            about.title = request.POST.get('title')
            about.bio = request.POST.get('bio')
            about.email = request.POST.get('email')
            about.phone = request.POST.get('phone') or None
            about.location = request.POST.get('location') or None
            about.github = request.POST.get('github') or None
            about.linkedin = request.POST.get('linkedin') or None
            about.twitter = request.POST.get('twitter') or None
            
            # Handle image uploads
            if 'profile_image' in request.FILES:
                about.profile_image = request.FILES['profile_image']
            if 'resume' in request.FILES:
                about.resume = request.FILES['resume']
            
            about.save()
            messages.success(request, 'Profile information updated successfully!')
            return redirect('admin:dashboard')
        except Exception as e:
            messages.error(request, f'Error updating profile: {str(e)}')
    
    context = {'about': about}
    return render(request, 'admin_panel/about/form.html', context)


# Message Management
@admin_required
def messages_list(request):
    """List all contact messages"""
    messages_qs = Contact.objects.all().order_by('-created_at')
    
    # Filter by read status
    read_filter = request.GET.get('read', '')
    if read_filter == 'true':
        messages_qs = messages_qs.filter(is_read=True)
    elif read_filter == 'false':
        messages_qs = messages_qs.filter(is_read=False)
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        messages_qs = messages_qs.filter(
            Q(name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(subject__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(messages_qs, 15)
    page_number = request.GET.get('page')
    messages_page = paginator.get_page(page_number)
    
    context = {
        'messages': messages_page,
        'search_query': search_query,
        'read_filter': read_filter,
        'total_count': paginator.count,
        'unread_count': Contact.objects.filter(is_read=False).count(),
    }
    return render(request, 'admin_panel/messages/list.html', context)


@admin_required
def message_detail(request, pk):
    """View message details"""
    message = get_object_or_404(Contact, pk=pk)
    
    # Mark as read
    if not message.is_read:
        message.is_read = True
        message.save()
    
    return render(request, 'admin_panel/messages/detail.html', {'message': message})


@admin_required
def message_delete(request, pk):
    """Delete message"""
    message = get_object_or_404(Contact, pk=pk)
    
    if request.method == 'POST':
        sender = message.name
        message.delete()
        messages.success(request, f'Message from "{sender}" deleted!')
        return redirect('admin:messages_list')
    
    context = {'message': message}
    return render(request, 'admin_panel/messages/delete_confirm.html', context)


@admin_required
def message_mark_read(request, pk):
    """Mark message as read"""
    message = get_object_or_404(Contact, pk=pk)
    message.is_read = True
    message.save()
    return redirect('admin:messages_list')


@admin_required
def message_mark_unread(request, pk):
    """Mark message as unread"""
    message = get_object_or_404(Contact, pk=pk)
    message.is_read = False
    message.save()
    return redirect('admin:messages_list')
