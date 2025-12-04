from django.db import models

# Create your models here.
class DjUser(models.Model):
    id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=100)

    class Meta:
        db_table = 'dj_user'