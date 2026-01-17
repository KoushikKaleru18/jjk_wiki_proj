from django.contrib import admin
from .models import FundamentalTopic, Technique, Character, Event


@admin.register(FundamentalTopic)
class FundamentalTopicAdmin(admin.ModelAdmin):
    list_display = ('title', 'description_preview')
    search_fields = ('title', 'description')
    list_per_page = 25
    
    def description_preview(self, obj):
        return obj.description[:100] + '...' if len(obj.description) > 100 else obj.description
    description_preview.short_description = 'Description'


@admin.register(Technique)
class TechniqueAdmin(admin.ModelAdmin):
    list_display = ('name', 'description_preview')
    search_fields = ('name', 'description')
    list_per_page = 25
    
    def description_preview(self, obj):
        return obj.description[:100] + '...' if len(obj.description) > 100 else obj.description
    description_preview.short_description = 'Description'


@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'grade', 'age', 'affiliation', 'has_domain')
    list_filter = ('role', 'grade', 'affiliation')
    search_fields = ('name', 'description', 'abilities')
    filter_horizontal = ('techniques',)
    list_per_page = 25
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'role', 'grade', 'age', 'affiliation')
        }),
        ('Description', {
            'fields': ('description',)
        }),
        ('Techniques & Abilities', {
            'fields': ('techniques', 'abilities', 'domain_expansion'),
            'classes': ('wide',)
        }),
    )
    
    def has_domain(self, obj):
        return bool(obj.domain_expansion)
    has_domain.boolean = True
    has_domain.short_description = 'Domain Expansion'


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('date', 'description_preview', 'character_count')
    search_fields = ('date', 'description')
    filter_horizontal = ('involved_characters',)
    list_per_page = 25
    
    fieldsets = (
        ('Event Details', {
            'fields': ('date', 'description')
        }),
        ('Involved Characters', {
            'fields': ('involved_characters',),
            'classes': ('wide',)
        }),
    )
    
    def description_preview(self, obj):
        return obj.description[:80] + '...' if len(obj.description) > 80 else obj.description
    description_preview.short_description = 'Description'
    
    def character_count(self, obj):
        return obj.involved_characters.count()
    character_count.short_description = 'Characters Involved'


# Customize admin site headers
admin.site.site_header = "JJK Wiki Administration"
admin.site.site_title = "JJK Wiki Admin"
admin.site.index_title = "Welcome to JJK Wiki Admin Panel"


from django.utils.html import format_html
from django.utils import timezone
from .models import ContentSuggestion

@admin.register(ContentSuggestion)
class ContentSuggestionAdmin(admin.ModelAdmin):
    list_display = ('content_info', 'field_name', 'suggested_by', 'status_badge', 'created_at')
    list_filter = ('status', 'content_type', 'created_at')
    search_fields = ('suggested_by__username', 'suggested_value', 'suggestion_reason')
    list_per_page = 25
    actions = ['approve_suggestions', 'reject_suggestions']
    
    fieldsets = (
        ('Content Information', {
            'fields': ('content_type', 'object_id', 'field_name', 'status')
        }),
        ('Suggestion Details', {
            'fields': ('original_value', 'suggested_value', 'suggestion_reason'),
            'classes': ('wide',)
        }),
        ('User Information', {
            'fields': ('suggested_by', 'created_at')
        }),
        ('Review', {
            'fields': ('reviewed_by', 'reviewed_at', 'review_notes'),
            'classes': ('wide',)
        }),
    )
    
    readonly_fields = ('created_at', 'suggested_by', 'original_value')
    
    def content_info(self, obj):
        content_obj = obj.get_content_object()
        if content_obj:
            return f"{obj.get_content_type_display()}: {content_obj}"
        return f"{obj.get_content_type_display()} (ID: {obj.object_id})"
    content_info.short_description = 'Content'
    
    def status_badge(self, obj):
        colors = {
            'pending': '#ffc107',
            'approved': '#00ff7f',
            'rejected': '#ff006e'
        }
        color = colors.get(obj.status, '#ccc')
        return format_html(
            '<span style="background: {}; color: #000; padding: 4px 12px; border-radius: 12px; font-weight: 600;">{}</span>',
            color, obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    
    def apply_suggestion(self, suggestion, reviewer):
        """Helper to apply a suggestion and update its status"""
        content_obj = suggestion.get_content_object()
        if content_obj:
            # Apply the change to the target object
            setattr(content_obj, suggestion.field_name, suggestion.suggested_value)
            content_obj.save()
            
            # Update suggestion metadata
            suggestion.status = 'approved'
            suggestion.reviewed_by = reviewer
            suggestion.reviewed_at = timezone.now()
            suggestion.save()
            return True
        return False

    def save_model(self, request, obj, form, change):
        """Handle manual status changes in the admin detail view"""
        if change and 'status' in form.changed_data and obj.status == 'approved':
            # If manually changed to approved, apply it
            self.apply_suggestion(obj, request.user)
        super().save_model(request, obj, form, change)

    def approve_suggestions(self, request, queryset):
        """Approve selected suggestions via bulk action"""
        approved_count = 0
        for suggestion in queryset.filter(status='pending'):
            if self.apply_suggestion(suggestion, request.user):
                approved_count += 1
        
        self.message_user(request, f'{approved_count} suggestion(s) approved and applied.')
    approve_suggestions.short_description = 'Approve selected suggestions'
    
    def reject_suggestions(self, request, queryset):
        """Reject selected suggestions via bulk action"""
        updated = queryset.filter(status='pending').update(
            status='rejected',
            reviewed_by=request.user,
            reviewed_at=timezone.now()
        )
        self.message_user(request, f'{updated} suggestion(s) rejected.')
    reject_suggestions.short_description = 'Reject selected suggestions'
