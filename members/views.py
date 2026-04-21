from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.template import loader
from .models import Member

def members(request):
    mymembers = Member.objects.all()
    return render(request, 'members/all_members.html', {
        'mymembers': mymembers,
    })

def details(request, id):
    mymember = get_object_or_404(Member, id=id)
    return render(request, 'members/details.html', {
        'mymember': mymember,
    })
def main(request):
  mymembers = Member.objects.all()
  return render(request, 'members/main.html', {
      'mymembers': mymembers,
  })

def testing(request):
  context = {
    'fruits': ['Apple', 'Banana', 'Cherry'],   
  }
  return render(request, 'members/template.html', context)