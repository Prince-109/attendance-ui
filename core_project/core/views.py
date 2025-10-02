from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.utils.timezone import now
from .models import Guard, Attendance
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# Create your views here.

@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            if not username or not password:
                raise KeyError
        except (json.JSONDecodeError, KeyError):
            return JsonResponse({'error': 'Invalid JSON or missing fields'}, status=400)

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_active:
                # Check user role using groups
                if user.groups.filter(name__in=['admin', 'guard']).exists():
                    login(request, user)
                    token, created = Token.objects.get_or_create(user=user)
                    return JsonResponse({'message': 'Login successful', 'role': user.groups.first().name, 'token': token.key})
                else:
                    return JsonResponse({'error': 'Unauthorized role'}, status=403)
            else:
                return JsonResponse({'error': 'User account disabled'}, status=403)
        else:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)
    else:
        return JsonResponse({'error': 'POST method required'}, status=405)

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def check_in_view(request):
    data = request.data
    biometric_id = data.get('biometric_id')
    lat = data.get('latitude')
    lng = data.get('longitude')
    if not biometric_id or lat is None or lng is None:
        return Response({'error': 'Missing biometric_id, latitude or longitude'}, status=400)

    try:
        guard = Guard.objects.get(user=request.user)
    except Guard.DoesNotExist:
        return Response({'error': 'Guard not found'}, status=404)

    # Validate biometric
    if biometric_id != guard.biometric_id:
        return Response({'error': 'Biometric validation failed'}, status=403)

    # Validate location (example: within 0.01 degrees of a fixed location)
    allowed_lat = 40.7128  # Example latitude
    allowed_lng = -74.0060  # Example longitude
    if abs(lat - allowed_lat) > 0.01 or abs(lng - allowed_lng) > 0.01:
        return Response({'error': 'Location validation failed'}, status=403)

    today = now().date()
    attendance, created = Attendance.objects.get_or_create(guard=guard, date=today)
    if attendance.time_in:
        return Response({'error': 'Already checked in'}, status=400)

    attendance.time_in = now()
    attendance.check_in_lat = lat
    attendance.check_in_lng = lng
    attendance.status = 'present'
    attendance.save()

    return Response({'message': 'Check-in successful', 'time_in': attendance.time_in})

@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def check_out_view(request):
    data = request.data
    biometric_id = data.get('biometric_id')
    lat = data.get('latitude')
    lng = data.get('longitude')
    if not biometric_id or lat is None or lng is None:
        return Response({'error': 'Missing biometric_id, latitude or longitude'}, status=400)

    try:
        guard = Guard.objects.get(user=request.user)
    except Guard.DoesNotExist:
        return Response({'error': 'Guard not found'}, status=404)

    # Validate biometric
    if biometric_id != guard.biometric_id:
        return Response({'error': 'Biometric validation failed'}, status=403)

    # Validate location (example: within 0.01 degrees of a fixed location)
    allowed_lat = 40.7128  # Example latitude
    allowed_lng = -74.0060  # Example longitude
    if abs(lat - allowed_lat) > 0.01 or abs(lng - allowed_lng) > 0.01:
        return Response({'error': 'Location validation failed'}, status=403)

    today = now().date()
    try:
        attendance = Attendance.objects.get(guard=guard, date=today)
    except Attendance.DoesNotExist:
        return Response({'error': 'No check-in record found for today'}, status=404)

    if attendance.time_out:
        return Response({'error': 'Already checked out'}, status=400)

    attendance.time_out = now()
    attendance.check_out_lat = lat
    attendance.check_out_lng = lng
    attendance.save()

    return Response({'message': 'Check-out successful', 'time_out': attendance.time_out})
