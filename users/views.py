
from rest_framework.views import APIView
from core.permissions import IsAdmin   
from rest_framework.permissions import IsAuthenticated

class UserListView(APIView):
    permission_classes = [IsAdmin]   

    def get(self, request):
        return Response({"message": "Only admin can see this"})

# Create your views here.
