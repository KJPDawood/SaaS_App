import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'akounto.settings')
os.environ.setdefault('DJANGO_TEST', 'True')

sys.path.insert(0, str(BASE_DIR))

from django.core.management import execute_from_command_line

if __name__ == '__main__':
    execute_from_command_line(sys.argv)
