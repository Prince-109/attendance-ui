from core.models import Guard, Attendance

print('All Guards:')
for g in Guard.objects.all():
    print(g)

print('All Attendances:')
for a in Attendance.objects.all():
    print(a)

print('Attendance for John:')
for a in Attendance.objects.filter(guard__name='John Doe'):
    print(a)

# Test relationships
print('Guard for Attendance:')
for a in Attendance.objects.all():
    print(f"{a} - Guard: {a.guard}")
