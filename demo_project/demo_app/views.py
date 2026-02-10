from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Home(request):
    text='''<h1 style=color:#8B008B>About Myself<h1>
    <p style=color:#778899 >I am Akumath Saniya from Madanapalle currently working on 
    developing my WebDevelopment Skills at VJISS,I am an enthusiastic learner and passionate 
    on Artificial Intelligence.<p>
    <h1 style=color:#8B008B>About My College Life<h1>
    <p style=color:#778899>I am studying at SASTRA Univerity,My College was  fine
    but not exactly what i expected,it is located in Kumbakonam which is far away
    from my home town,i have learnt many things there while coming to studies 
    it was okay but it could be way better than this.<p>'''
    return HttpResponse(text)