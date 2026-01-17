
import os
import sys
import django

# Add project root to path
sys.path.append(os.getcwd())

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jjk_wiki.settings')
django.setup()

from django.db import connection
from core.models import ContentSuggestion

def check_db():
    tables = connection.introspection.table_names()
    print(f"Existing tables: {tables}")
    if 'core_contentsuggestion' in tables:
        print("SUCCESS: core_contentsuggestion table exists.")
    else:
        print("FAILURE: core_contentsuggestion table MISSING.")

if __name__ == '__main__':
    check_db()
