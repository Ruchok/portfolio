from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Service, Skill, About, Contact, Gallery, Publication


class CustomAdminSite(admin.AdminSite):
    """Customized Admin Site"""
    site_header = '📊 Portfolio Management System'
    site_title = 'Portfolio Admin'
    index_title = 'Welcome to Your Portfolio Dashboard'
    
    def index(self, request, extra_context=None):
        """Custom index page with statistics"""
        from django.apps import apps
        
        extra_context = extra_context or {}
        extra_context['site_header'] = self.site_header
        
        # Get statistics
        extra_context['projects_count'] = Service.objects.count()
        extra_context['skills_count'] = Skill.objects.count()
        extra_context['messages_count'] = Contact.objects.filter(is_read=False).count()
        extra_context['featured_count'] = Service.objects.filter(is_featured=True).count()
        
        return super().index(request, extra_context)


# Create custom admin site instance
admin_site = CustomAdminSite(name='portfolio_admin')


@admin.register(Service, site=admin_site)
class ServiceAdmin(admin.ModelAdmin):
    """Advanced Service Admin"""
    
    list_display = ('get_title_with_icon', 'get_technologies_display', 'is_featured', 'get_status_badge', 'created_at', 'get_actions_buttons')
    list_filter = ('is_featured', 'created_at', 'updated_at')
    search_fields = ('title', 'description', 'technologies')
    readonly_fields = ('created_at', 'updated_at', 'get_preview')
    
    fieldsets = (
        ('📌 Basic Information', {
            'fields': ('title', 'description')
        }),
        ('🎨 Media', {
            'fields': ('image', 'get_preview'),
            'description': 'Upload service image and preview'
        }),
        ('🛠️ Technical Details', {
            'fields': ('technologies',),
            'description': 'Enter technologies separated by commas (e.g., Django, React, MySQL)'
        }),
        ('🔗 Links', {
            'fields': ('project_url', 'github_url'),
            'classes': ('collapse',)
        }),
        ('⭐ Settings', {
            'fields': ('is_featured',),
            'classes': ('collapse',)
        }),
        ('⏰ Dates', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_title_with_icon(self, obj):
        return format_html(
            '<strong>📁 {}</strong>',
            obj.title
        )
    get_title_with_icon.short_description = 'Service'
    
    def get_technologies_display(self, obj):
        techs = obj.technologies.split(',')[:3]
        badges = ' '.join([
            format_html('<span style="background: #667eea; color: white; padding: 3px 8px; border-radius: 3px; margin-right: 5px; font-size: 11px;">{}</span>', tech.strip())
            for tech in techs
        ])
        return format_html(badges)
    get_technologies_display.short_description = 'Technologies'
    
    def get_status_badge(self, obj):
        if obj.is_featured:
            return format_html(
                '<span style="background: #10b981; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">⭐ Featured</span>'
            )
        return format_html(
            '<span style="background: #6b7280; color: white; padding: 5px 10px; border-radius: 4px;">Regular</span>'
        )
    get_status_badge.short_description = 'Status'
    
    def get_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="300" height="200" style="border-radius: 8px; object-fit: cover;" />',
                obj.image.url
            )
        return '❌ No image uploaded'
    get_preview.short_description = 'Image Preview'
    
    def get_actions_buttons(self, obj):
        return format_html(
            '<a class="button" href="{}">Edit</a>&nbsp;'
            '<a class="button" href="{}">Delete</a>',
            reverse('admin:portfolio_service_change', args=[obj.pk]),
            reverse('admin:portfolio_service_delete', args=[obj.pk])
        )
    get_actions_buttons.short_description = 'Actions'


@admin.register(Skill, site=admin_site)
class SkillAdmin(admin.ModelAdmin):
    """Advanced Skill Admin"""
    
    list_display = ('get_skill_name', 'get_category_badge', 'get_proficiency_bar', 'get_edit_button')
    list_filter = ('category', 'proficiency')
    search_fields = ('name',)
    
    fieldsets = (
        ('🎯 Skill Information', {
            'fields': ('name', 'category')
        }),
        ('📊 Proficiency Level', {
            'fields': ('proficiency',),
            'description': 'Rate your proficiency level from Beginner to Expert'
        }),
    )
    
    def get_skill_name(self, obj):
        icons = {
            'Frontend': '🎨',
            'Backend': '⚙️',
            'Database': '💾',
            'Tools': '🔧',
            'Other': '📦'
        }
        icon = icons.get(obj.category, '✨')
        return format_html('<strong>{} {}</strong>', icon, obj.name)
    get_skill_name.short_description = 'Skill'
    
    def get_category_badge(self, obj):
        colors = {
            'Frontend': '#f97316',
            'Backend': '#3b82f6',
            'Database': '#8b5cf6',
            'Tools': '#10b981',
            'Other': '#6b7280'
        }
        color = colors.get(obj.category, '#6b7280')
        return format_html(
            '<span style="background: {}; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">{}</span>',
            color, obj.category
        )
    get_category_badge.short_description = 'Category'
    
    def get_proficiency_bar(self, obj):
        proficiency_names = {1: 'Beginner', 2: 'Intermediate', 3: 'Advanced', 4: 'Expert'}
        proficiency_text = proficiency_names.get(obj.proficiency, 'Unknown')
        
        bar_width = obj.proficiency * 25
        return format_html(
            '<div style="background: #e5e7eb; border-radius: 4px; overflow: hidden; width: 150px;">'
            '<div style="background: #667eea; height: 20px; width: {}%; display: flex; align-items: center; justify-content: center; color: white; font-size: 11px; font-weight: bold;">{}</div>'
            '</div>',
            bar_width, proficiency_text
        )
    get_proficiency_bar.short_description = 'Proficiency'
    
    def get_edit_button(self, obj):
        return format_html(
            '<a class="button" href="{}">Edit</a>',
            reverse('admin:portfolio_skill_change', args=[obj.pk])
        )
    get_edit_button.short_description = 'Action'


@admin.register(About, site=admin_site)
class AboutAdmin(admin.ModelAdmin):
    """Advanced About Admin"""
    
    list_display = ('get_title_display', 'get_profile_preview', 'email', 'location')
    readonly_fields = ('get_profile_preview_large',)
    
    fieldsets = (
        ('👤 Profile Information', {
            'fields': ('title', 'bio', 'profile_image', 'get_profile_preview_large')
        }),
        ('📧 Contact Details', {
            'fields': ('email', 'phone', 'location')
        }),
        ('🔗 Social Media', {
            'fields': ('github', 'linkedin', 'twitter'),
            'description': 'Add your social media profile links'
        }),
        ('📄 Resume', {
            'fields': ('resume',),
            'classes': ('collapse',)
        }),
    )
    
    def get_title_display(self, obj):
        return format_html('<strong>👤 {}</strong>', obj.title)
    get_title_display.short_description = 'Name'
    
    def get_profile_preview(self, obj):
        if obj.profile_image:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius: 50%; object-fit: cover;" />',
                obj.profile_image.url
            )
        return '❌ No profile image'
    get_profile_preview.short_description = 'Profile Picture'
    
    def get_profile_preview_large(self, obj):
        if obj.profile_image:
            return format_html(
                '<img src="{}" width="200" height="200" style="border-radius: 10px; object-fit: cover;" />',
                obj.profile_image.url
            )
        return '❌ No profile image uploaded'
    get_profile_preview_large.short_description = 'Profile Picture Preview'


@admin.register(Contact, site=admin_site)
class ContactAdmin(admin.ModelAdmin):
    """Advanced Contact Admin with message management"""
    
    list_display = ('get_sender_info', 'get_subject_display', 'get_status_badge', 'created_at', 'get_actions')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'email', 'name', 'get_message_display')
    actions = ['mark_as_read', 'mark_as_unread', 'delete_messages']
    
    fieldsets = (
        ('📨 Message Details', {
            'fields': ('name', 'email', 'subject')
        }),
        ('💬 Message Content', {
            'fields': ('get_message_display',),
            'classes': ('wide',)
        }),
        ('⏰ Metadata', {
            'fields': ('created_at', 'is_read'),
            'classes': ('collapse',)
        }),
    )
    
    def get_sender_info(self, obj):
        return format_html(
            '<strong>📧 {}</strong><br><small style="color: #666;">{}</small>',
            obj.name, obj.email
        )
    get_sender_info.short_description = 'From'
    
    def get_subject_display(self, obj):
        return format_html('<strong>{}</strong>', obj.subject[:50] + ('...' if len(obj.subject) > 50 else ''))
    get_subject_display.short_description = 'Subject'

    def get_status_badge(self, obj):
        if not obj.is_read:
            return format_html(
                '<span style="background: #f97316; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">🔔 Unread</span>'
            )
        return format_html(
            '<span style="background: #10b981; color: white; padding: 5px 10px; border-radius: 4px;">✅ Read</span>'
        )
    get_status_badge.short_description = 'Status'

    def get_message_display(self, obj):
        return format_html(
            '<div style="background: #f3f4f6; padding: 15px; border-radius: 8px; border-left: 4px solid #667eea; white-space: pre-wrap; word-wrap: break-word;">{}</div>',
            obj.message
        )
    get_message_display.short_description = 'Message'

    def get_actions(self, obj):
        return format_html(
            '<a class="button" href="{}">View</a>',
            reverse('admin:portfolio_contact_change', args=[obj.pk])
        )
    get_actions.short_description = 'Actions'

    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'✅ {updated} message(s) marked as read.')
    mark_as_read.short_description = '✅ Mark selected messages as read'

    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(request, f'🔔 {updated} message(s) marked as unread.')
    mark_as_unread.short_description = '🔔 Mark selected messages as unread'

    def delete_messages(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'🗑️ {count} message(s) deleted.')
    delete_messages.short_description = '🗑️ Delete selected messages'


@admin.register(Gallery, site=admin_site)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'caption')
    readonly_fields = ('created_at',)


@admin.register(Publication, site=admin_site)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'authors', 'journal', 'publication_date')
    search_fields = ('title', 'authors', 'journal')
    list_filter = ('publication_date',)
    readonly_fields = ('created_at',)


