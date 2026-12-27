from django.urls import path
from . import views

app_name = "myA_Surveys"
urlpatterns = [
    path("test/", views.myf_test, name="myu_index"),
    path("<int:question_id>/", views.myf_detail, name="myu_detail"),
    path("<int:question_id>/submit/", views.myf_submit, name="myu_submit"),
    path("<int:question_id>/results/", views.myf_results, name="myu_results"),
]