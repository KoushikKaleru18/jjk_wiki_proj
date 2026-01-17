from django.urls import path
from .views import (HomeView, FundamentalListView, FundamentalDetailView, 
                    CharacterListView, character_detail, EventListView, EventDetailView,
                    UserRegisterView, suggest_edit, MySuggestionsView)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('fundamentals/', FundamentalListView.as_view(), name='fundamental_list'),
    path('fundamentals/<int:pk>/', FundamentalDetailView.as_view(), name='fundamental_detail'),
    path('characters/', CharacterListView.as_view(), name='character_list'),
    path('characters/<int:pk>/', character_detail, name='character_detail'),
    path('events/', EventListView.as_view(), name='event_list'),
    path('events/<int:pk>/', EventDetailView.as_view(), name='event_detail'),
    
    # User authentication and suggestions
    path('register/', UserRegisterView.as_view(), name='register'),
    path('my-suggestions/', MySuggestionsView.as_view(), name='my_suggestions'),
    path('suggest/<str:content_type>/<int:object_id>/<str:field_name>/', suggest_edit, name='suggest_edit'),
]
