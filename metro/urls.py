from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CityListView,
    BranchListView,
    CityDetailView,
    BranchDetailView,
    StationVisitListCreateView,
    StationVisitDetailView,
    LoginView
)


urlpatterns = [
    path("cities/", CityListView.as_view(), name="city-list"),
    path("branches/", BranchListView.as_view(), name="branch-list"),

    path(
        "cities/<int:city_id>/",
        CityDetailView.as_view(),
        name="city-detail"
    ),

    path(
        "branches/<int:branch_id>/",
        BranchDetailView.as_view(),
        name="branch-detail"
    ),
    
    path(
        "visits/",
        StationVisitListCreateView.as_view(),
        name="visit-list-create"
    ),
    path(
        "visits/<int:visit_id>/",
        StationVisitDetailView.as_view(),
        name="visit-detail"
    ),
    
    path("auth/login/", LoginView.as_view(), name="login"),
    path(
        "auth/refresh/",
        TokenRefreshView.as_view(),
        name="token-refresh"
    ),
]