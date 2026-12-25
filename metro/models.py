from django.db import models
from django.contrib.auth.hashers import make_password, check_password


class City(models.Model):
    city_id = models.AutoField(primary_key=True)
    city_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.city_name

    class Meta:
        managed = False
        db_table = "city"


class Branch(models.Model):
    branch_id = models.AutoField(primary_key=True)
    branch_title = models.CharField(max_length=255)
    city = models.ForeignKey(
        City,
        on_delete=models.DO_NOTHING
    )
    branch_name = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    branch_color = models.CharField(
        max_length=7,
        blank=True,
        null=True
    )

    def __str__(self):
        return self.branch_title

    class Meta:
        managed = False
        db_table = "branch"


class Station(models.Model):
    station_id = models.AutoField(primary_key=True)
    station_name = models.CharField(max_length=150)
    branch = models.ForeignKey(
        Branch,
        on_delete=models.DO_NOTHING
    )
    station_order = models.IntegerField()

    def __str__(self):
        return self.station_name

    class Meta:
        managed = False
        db_table = "station"
        unique_together = (
            ("branch", "station_name"),
            ("branch", "station_order"),
        )


class MetroUser(models.Model):
    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(max_length=100, unique=True)
    user_password = models.CharField(max_length=255)

    def set_password(self, raw_password):
        self.user_password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.user_password)

    @property
    def is_authenticated(self):
        return True

    @property
    def is_anonymous(self):
        return False

    @property
    def is_active(self):
        return True

    def __str__(self):
        return self.user_name

    class Meta:
        managed = False
        db_table = "users"


class StationVisit(models.Model):
    visit_id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        MetroUser,
        on_delete=models.DO_NOTHING
    )
    station = models.ForeignKey(
        Station,
        on_delete=models.DO_NOTHING
    )
    visited_at = models.DateTimeField(auto_now_add=True)
    description = models.CharField(
        max_length=500,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.user} — {self.station}"

    class Meta:
        managed = False
        db_table = "station_visits"
