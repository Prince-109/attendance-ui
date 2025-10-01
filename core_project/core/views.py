from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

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
                    return JsonResponse({'message': 'Login successful', 'role': user.groups.first().name})
                else:
                    return JsonResponse({'error': 'Unauthorized role'}, status=403)
            else:
                return JsonResponse({'error': 'User account disabled'}, status=403)
        else:
            return JsonResponse({'error': 'Invalid credentials'}, status=401)
    else:
        return JsonResponse({'error': 'POST method required'}, status=405)
