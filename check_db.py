import os
import sys
import django
sys.path.append('core_project')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core_project.settings')
django.setup()

from core.models import Attendance

for a in Attendance.objects.all():
    print(a.guard.user.username, a.date, a.time_in, a.time_out, a.status, a.check_in_lat, a.check_in_lng, a.check_out_lat, a.check_out_lng)
