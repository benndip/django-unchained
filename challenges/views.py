from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
# Create your views here.

monthly_challenges = {
    "january": "Walk for at least 10 mins everyday",
    "february": "Walk for at least 20 mins everyday",
    "march": "Walk for at least 30 mins everyday",
    "april": "Walk for at least 40 mins everyday",
    "may": "Walk for at least 50 mins everyday",
    "june": "Walk for at least 60 mins everyday",
    "july": "Walk for at least 70 mins everyday",
    "august": "Walk for at least 80 mins everyday",
    "september": "Walk for at least 90 mins everyday",
    "october": "Walk for at least 100 mins everyday",
    "november": "Walk for at least 110 mins everyday",
    "december": "Walk for at least 120 mins everyday",
}

def index(request):
    list_items = ""
    months = list(monthly_challenges.keys())
    
    for month in months:
        capitalized_moth = month.capitalize()
        month_path = reverse("month-challenge", args=[month])
        list_items += f"<li><a href=\"{month_path}\">{capitalized_moth}</a></li>"

    response_data = f"<ul>{list_items}</ul>"
    return HttpResponse(response_data)

def monthly_challenge_by_number(_, month):
    months = list(monthly_challenges.keys())
    if month > len(months):
        return HttpResponseNotFound("This month is not supported")
    forward_month = months[month-1]
    redirect_path = reverse("month-challenge", args=[forward_month]) # The path will now be: "challenges/January" for example
    return HttpResponseRedirect(redirect_path)

def monthly_challenge(request, month):
    try:
        challenges_text = monthly_challenges[month]
        response_data = f"<h1>{challenges_text}</h1>"
        return HttpResponse(response_data)
    except:
        return HttpResponseNotFound("This month is not supported")