from django.shortcuts import render
from .forms import FeedbackForm
from .models import Feedback

def feedback_view(request):
    message = ""
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            message = "Дякуємо за ваш відгук!"
            form = FeedbackForm()
    else:
        form = FeedbackForm()


    feedback_list = Feedback.objects.all().order_by("-created_at")

    return render(request, "feedback/feedback.html", {
        "form": form,
        "message": message,
        "feedback_list": feedback_list
    })