import datetime
from django.db import models
from django.utils import timezone

class mym_Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return self.question_text

class mym_Answer(models.Model):
    question = models.ForeignKey(mym_Question, on_delete=models.CASCADE)
    answer_text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.answer_text[:50]