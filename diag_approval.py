
import os
import sys
import django

# Add project root to path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jjk_wiki.settings')
django.setup()

from core.models import Character, ContentSuggestion
from django.utils import timezone
from django.contrib.auth.models import User

def diagnostic():
    # 1. Get a character
    char = Character.objects.first()
    if not char:
        print("No characters found!")
        return
    
    print(f"Testing with Character: {char.name} (ID: {char.id})")
    print(f"Initial Description: {char.description[:50]}...")
    
    # 2. Get or create a test user
    user, _ = User.objects.get_or_create(username='test_diag_user')
    
    # 3. Create a pending suggestion
    new_desc = char.description + " [UPDATED BY SUGGESTION]"
    suggestion = ContentSuggestion.objects.create(
        content_type='character',
        object_id=char.id,
        field_name='description',
        original_value=char.description,
        suggested_value=new_desc,
        suggested_by=user,
        status='pending'
    )
    print(f"Created Suggestion (ID: {suggestion.id})")
    
    # 4. Simulate approval logic
    print("Approving suggestion...")
    content_obj = suggestion.get_content_object()
    if content_obj:
        print(f"Found content object: {content_obj.name}")
        setattr(content_obj, suggestion.field_name, suggestion.suggested_value)
        content_obj.save()
        
        suggestion.status = 'approved'
        suggestion.reviewed_by = user
        suggestion.reviewed_at = timezone.now()
        suggestion.save()
        print("Approval saved.")
    else:
        print("FAILED to find content object via get_content_object()")
    
    # 5. Verify character update
    char.refresh_from_db()
    print(f"Updated Description: {char.description[:100]}...")
    if "[UPDATED BY SUGGESTION]" in char.description:
        print("SUCCESS: Character was successfully updated in database!")
    else:
        print("FAILURE: Character was NOT updated in database!")

if __name__ == '__main__':
    diagnostic()
