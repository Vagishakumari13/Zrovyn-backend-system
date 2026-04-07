from rest_framework.views import APIView
from core.permissions import IsAdmin

class DashboardView(APIView):
    permission_classes = [IsAdmin]
# Create your views here.
