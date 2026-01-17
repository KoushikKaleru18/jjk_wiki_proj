from django.db import models
from django.urls import reverse

class FundamentalTopic(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('fundamental_detail', args=[self.pk])

class Technique(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name

class Character(models.Model):
    GRADE_CHOICES = [
        ('Special Grade', 'Special Grade'),
        ('Grade 1', 'Grade 1'),
        ('Grade 2', 'Grade 2'),
        ('Grade 3', 'Grade 3'),
        ('Grade 4', 'Grade 4'),
        ('Ungraded', 'Ungraded'),
    ]
    
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=100)  # e.g., 'Sorcerer', 'Curse'
    grade = models.CharField(max_length=50, choices=GRADE_CHOICES, default='Ungraded')
    age = models.CharField(max_length=50, blank=True, null=True)
    affiliation = models.CharField(max_length=200, blank=True, null=True)  # e.g., 'Tokyo Jujutsu High'
    description = models.TextField()
    abilities = models.TextField(blank=True, null=True, help_text='Other abilities and skills')
    domain_expansion = models.TextField(blank=True, null=True, help_text='Domain Expansion details')
    techniques = models.ManyToManyField(Technique, blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('character_detail', args=[self.pk])

class Event(models.Model):
    date = models.CharField(max_length=100)
    description = models.TextField()
    involved_characters = models.ManyToManyField(Character, blank=True)

    def __str__(self):
        return f"{self.date}: {self.description[:50]}..."

    def get_absolute_url(self):
        return reverse('event_detail', args=[self.pk])

class ContentSuggestion(models.Model):
    """Model for tracking user-submitted content edit suggestions"""
    CONTENT_TYPE_CHOICES = [
        ('character', 'Character'),
        ('fundamental', 'Fundamental Topic'),
        ('event', 'Event'),
        ('technique', 'Technique'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]
    
    # Content identification
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPE_CHOICES)
    object_id = models.IntegerField()
    field_name = models.CharField(max_length=50, help_text='Field being edited (e.g., description, abilities)')
    
    # Original and suggested content
    original_value = models.TextField()
    suggested_value = models.TextField()
    
    # User and status info
    suggested_by = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='suggestions')
    suggestion_reason = models.TextField(blank=True, null=True, help_text='Why this change is needed')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Admin review
    reviewed_by = models.ForeignKey('auth.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_suggestions')
    review_notes = models.TextField(blank=True, null=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['content_type', 'object_id']),
        ]
    
    def __str__(self):
        return f"{self.get_content_type_display()} - {self.field_name} by {self.suggested_by.username}"
    
    def get_content_object(self):
        """Get the actual object being suggested for edit"""
        model_map = {
            'character': Character,
            'fundamental': FundamentalTopic,
            'event': Event,
            'technique': Technique,
        }
        model = model_map.get(self.content_type)
        if model:
            try:
                return model.objects.get(pk=self.object_id)
            except model.DoesNotExist:
                return None
        return None
