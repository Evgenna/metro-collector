from rest_framework import serializers

from .models import City, Branch, Station, StationVisit


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ["city_id", "city_name"]



class StationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Station
        fields = [
            "station_id",
            "station_name",
            "station_order",
        ]


class BranchSerializer(serializers.ModelSerializer):
    city = CitySerializer(read_only=True)

    class Meta:
        model = Branch
        fields = [
            "branch_id",
            "branch_title",
            "branch_name",
            "branch_color",
            "city",
        ]
class CityDetailSerializer(CitySerializer):
    branches = BranchSerializer(
        source="branch_set",
        many=True,
        read_only=True
    )
    
    class Meta(CitySerializer.Meta):
        fields = CitySerializer.Meta.fields + ["branches"]

class BranchDetailSerializer(BranchSerializer):
    stations = StationSerializer(
        source="station_set",
        many=True,
        read_only=True
    )

    class Meta(BranchSerializer.Meta):
        fields = BranchSerializer.Meta.fields + ["stations"]
    

class LoginSerializer(serializers.Serializer):
    user_name = serializers.CharField()
    password = serializers.CharField(write_only=True)


class StationVisitCreateSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(
        default=serializers.CurrentUserDefault()
    )

    class Meta:
        model = StationVisit
        fields = ["user", "station", "description"]


class StationVisitDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = StationVisit
        fields = ["visit_id", "user", "station", "visited_at", "description"]
        read_only_fields = ["visit_id", "user", "station"]