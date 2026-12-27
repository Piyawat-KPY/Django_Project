from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import mym_Answer, mym_Question

def myf_test(request):
    return HttpResponse(":)" )

def myf_detail(request, question_id):
    question = get_object_or_404(mym_Question, pk=question_id)
    return render(request, "myA_Surveys/detail.html", {"question": question})

def myf_submit(request, question_id):
    question = get_object_or_404(mym_Question, pk=question_id)
    text = request.POST.get("answer", "").strip()
    if not text:
        return render(
            request,
            "myA_Surveys/detail.html",
            {"question": question, "error_message": "Please enter your answer"},
        )
    mym_Answer.objects.create(question=question, answer_text=text)
    return HttpResponseRedirect(reverse("myA_Surveys:myu_results", args=(question.id,)))

def myf_results(request, question_id):
    question = get_object_or_404(mym_Question, pk=question_id)
    return render(request, "myA_Surveys/results.html", {"question": question})