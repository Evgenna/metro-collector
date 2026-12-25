
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.exceptions import AuthenticationFailed

from rest_framework_simplejwt.tokens import RefreshToken

from .models import City, Branch, Station, StationVisit, MetroUser
from .serializers import CitySerializer, BranchSerializer, CityDetailSerializer, BranchDetailSerializer, StationVisitCreateSerializer, StationVisitDetailSerializer, LoginSerializer


class CityListView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CitySerializer


class BranchListView(generics.ListAPIView):
    queryset = Branch.objects.select_related("city").all()
    serializer_class = BranchSerializer

class CityBranchListView(generics.ListAPIView):
    serializer_class = BranchSerializer

    def get_queryset(self):
        return Branch.objects.filter(
            city_id=self.kwargs["city_id"]
        ).select_related("city")

class CityDetailView(generics.RetrieveAPIView):
    queryset = City.objects.prefetch_related("branch_set")
    serializer_class = CityDetailSerializer
    lookup_field = "city_id"
        
class BranchDetailView(generics.RetrieveAPIView):
    queryset = Branch.objects.select_related("city").prefetch_related("station_set")
    serializer_class = BranchDetailSerializer
    lookup_field = "branch_id"

class StationVisitDetailView(generics.RetrieveUpdateAPIView):
    queryset = StationVisit.objects.select_related(
        "user",
        "station"
    )
    serializer_class = StationVisitDetailSerializer
    lookup_field = "visit_id"
    
class StationVisitListCreateView(generics.ListCreateAPIView):
    queryset = StationVisit.objects.all()
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return StationVisitCreateSerializer

        return StationVisitDetailSerializer

    def get_queryset(self):
        return StationVisit.objects.filter(
            user=self.request.user
        ).select_related("station", "station__branch")

class StationVisitDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = StationVisitDetailSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "visit_id"

    def get_queryset(self):
        return StationVisit.objects.filter(
            user=self.request.user
        ).select_related("user", "station")

class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user_name = serializer.validated_data["user_name"]
        password = serializer.validated_data["password"]

        user = MetroUser.objects.filter(
            user_name=user_name
        ).first()

        if not user or not user.check_password(password):
            raise AuthenticationFailed(
                "Invalid username or password"
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        })