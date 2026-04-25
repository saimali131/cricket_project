
from django.db import models

class Bowler(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    bowling_style = models.CharField(max_length=100)
    matches = models.IntegerField()
    innings = models.IntegerField()
    overs = models.FloatField()
    runs_conceded = models.IntegerField()
    wickets = models.IntegerField()
    maidens = models.IntegerField(default=0)
    best_bowling = models.CharField(max_length=20)

    def bowling_average(self):
        if self.wickets == 0:
            return "N/A"
        return round(self.runs_conceded / self.wickets, 2)

    def economy_rate(self):
        if self.overs == 0:
            return "N/A"
        return round(self.runs_conceded / self.overs, 2)

    def strike_rate(self):
        if self.wickets == 0:
            return "N/A"
        return round((self.overs * 6) / self.wickets, 2)

    def __str__(self):
        return self.name