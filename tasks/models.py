from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username
    
class Task(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField(null=True) #blank = True - baroi adminka, holi bosha kor kna
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField()
    due_date = models.DateTimeField() # ruz, moh, sol
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True) # vaktu soat

    class meta:
        db_table = 'tasks'
        managed = True
        verbose_name = 'Task'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return self.title