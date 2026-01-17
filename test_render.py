
import os
import sys
import django

# Add project root to path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jjk_wiki.settings')
django.setup()

from django.template.loader import render_to_string
from django.template import Template, Context

def test_rendering():
    try:
        print("Testing home.html rendering...")
        content = render_to_string('home.html', {})
        print("SUCCESS: home.html rendered.")
        
        print("\nTesting suggest_edit.html rendering (mock context)...")
        from core.models import Character, FundamentalTopic, Event, Technique
        char = Character.objects.first()
        if char:
            # We need to simulate the context objects
            ctx = {
                'content_object': char,
                'content_type': 'character',
                'field_name': 'description',
                'original_value': char.description,
                'form': {'suggested_value': 'test', 'suggestion_reason': 'test', 'as_p': 'Mock Form'},
                'user': char # Mock user as character object just for fields
            }
            # Add some basic fields to mock user if it doesn't have them
            char.is_authenticated = True
            char.username = "testuser"
            
            content = render_to_string('suggest_edit.html', ctx)
            print("SUCCESS: suggest_edit.html rendered.")
            print("First 100 chars:", content[:100])
        else:
            print("WARNING: No characters found to test detail/suggest views.")
            
    except Exception as e:
        print(f"FAILURE: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_rendering()
