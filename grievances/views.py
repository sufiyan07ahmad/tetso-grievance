# grievances/views.py
from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Grievance
from .serializers import GrievanceSerializer

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

# --- HTML PAGE VIEWS ---
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'index.html')

@login_required
def dashboard_view(request):
    return render(request, 'dashboard.html')

@login_required
def registry_view(request):
    return render(request, 'registry.html')

@login_required
def submit_view(request):
    return render(request, 'submit.html')

# --- API ENDPOINT ---
# SessionAuthentication enforces CSRF for browsers. We disable it here
# and use our own @csrf_exempt so fetch() calls work without the token header.
class CsrfExemptSessionAuthentication(SessionAuthentication):
    def enforce_csrf(self, request):
        return  # Skip CSRF check

@api_view(['POST', 'GET'])
@authentication_classes([CsrfExemptSessionAuthentication])
@permission_classes([IsAuthenticated])
def grievance_api(request):
    # Authentication is enforced by @permission_classes([IsAuthenticated]) above
    
    if request.method == 'POST':
        # Add the logged in user's email to the data
        # Treating student_email as the unique tie-in now instead of firebase uid
        data = request.data.copy()
        data['student_uid'] = request.user.email
        data['student_email'] = request.user.email
        
        name = f"{request.user.first_name} {request.user.last_name}".strip()
        if not name:
            name = request.user.username or request.user.email
        data['student_name'] = name
        
        serializer = GrievanceSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            print("Grievance submission error:", serializer.errors)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
    elif request.method == 'GET':
        grievances = Grievance.objects.filter(student_email=request.user.email).order_by('-created_at')
        serializer = GrievanceSerializer(grievances, many=True)
        return Response(serializer.data)