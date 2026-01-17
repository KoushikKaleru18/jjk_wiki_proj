from django.views.generic import TemplateView, ListView, DetailView
from django.db.models import Case, When, IntegerField
from .models import FundamentalTopic, Character, Event, Technique

class HomeView(TemplateView):
    template_name = 'home.html'

class FundamentalListView(ListView):
    model = FundamentalTopic
    template_name = 'fundamental_list.html'
    context_object_name = 'fundamentals'

class FundamentalDetailView(DetailView):
    model = FundamentalTopic
    template_name = 'fundamental_detail.html'

class CharacterListView(ListView):
    model = Character
    template_name = 'character_list.html'
    context_object_name = 'characters'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Define grade ordering (Special Grade first, then 1-4, then Ungraded)
        grade_order = Case(
            When(grade='Special Grade', then=0),
            When(grade='Grade 1', then=1),
            When(grade='Grade 2', then=2),
            When(grade='Grade 3', then=3),
            When(grade='Grade 4', then=4),
            When(grade='Ungraded', then=5),
            default=6,
            output_field=IntegerField(),
        )
        
        # Categorize characters by role and sort by grade
        all_characters = Character.objects.all()
        context['sorcerers'] = all_characters.filter(
            role__icontains='Sorcerer'
        ).exclude(
            role__icontains='Curse'
        ).annotate(
            grade_priority=grade_order
        ).order_by('grade_priority', 'name')
        
        context['curses'] = all_characters.filter(
            role__icontains='Curse'
        ).exclude(
            role__icontains='User'
        ).annotate(
            grade_priority=grade_order
        ).order_by('grade_priority', 'name')
        
        context['curse_users'] = all_characters.filter(
            role__icontains='Curse User'
        ).annotate(
            grade_priority=grade_order
        ).order_by('grade_priority', 'name')
        
        context['others'] = all_characters.exclude(
            role__icontains='Sorcerer'
        ).exclude(
            role__icontains='Curse'
        ).annotate(
            grade_priority=grade_order
        ).order_by('grade_priority', 'name')
        
        return context

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse

def character_detail(request, pk):
    """Function-based view for character detail with explicit rendering"""
    character = get_object_or_404(Character, pk=pk)
    return render(request, 'character_detail.html', {'object': character, 'character': character})

class EventListView(ListView):
    model = Event
    template_name = 'event_list.html'
    context_object_name = 'events'
    ordering = ['date']  # Chronological

class EventDetailView(DetailView):
    model = Event
    template_name = 'event_detail.html'

# Authentication Views
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic.edit import CreateView, FormView
from django.urls import reverse_lazy, reverse
from .forms import UserRegisterForm, ContentSuggestionForm
from .models import ContentSuggestion
from django.utils import timezone

class UserRegisterView(CreateView):
    """User registration view"""
    form_class = UserRegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, 'Account created successfully! Please log in.')
        return response

@login_required
def suggest_edit(request, content_type, object_id, field_name):
    """Function-based view for content edit suggestions"""
    model_map = {
        'character': Character,
        'fundamental': FundamentalTopic,
        'event': Event,
        'technique': Technique,
    }
    model = model_map.get(content_type)
    if not model:
        messages.error(request, 'Invalid content type')
        return redirect('home')
    
    obj = get_object_or_404(model, pk=object_id)
    original_value = getattr(obj, field_name, '')
    
    if request.method == 'POST':
        form = ContentSuggestionForm(request.POST)
        if form.is_valid():
            suggestion = form.save(commit=False)
            suggestion.content_type = content_type
            suggestion.object_id = object_id
            suggestion.field_name = field_name
            suggestion.original_value = original_value
            suggestion.suggested_by = request.user
            suggestion.save()
            
            messages.success(request, 'Your suggestion has been submitted for review!')
            return redirect(obj.get_absolute_url())
    else:
        form = ContentSuggestionForm()
        
    context = {
        'form': form,
        'content_object': obj,
        'content_type': content_type,
        'field_name': field_name,
        'original_value': original_value,
    }
    return render(request, 'suggest_edit.html', context)


class MySuggestionsView(LoginRequiredMixin, ListView):
    """View user's own suggestions"""
    model = ContentSuggestion
    template_name = 'my_suggestions.html'
    context_object_name = 'suggestions'
    paginate_by = 20
    
    def get_queryset(self):
        return ContentSuggestion.objects.filter(suggested_by=self.request.user)
