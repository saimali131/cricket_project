from django.shortcuts import render, redirect
from .models import Bowler
from .forms import BowlerForm

def showAll(request):
    bowlers = Bowler.objects.all()
    return render(request, 'showAll.html', {'bowlers': bowlers})

def insertBowler(request):
    form = BowlerForm()
    if request.method == 'POST':
        form = BowlerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('showAll')
    return render(request, 'insertForm.html', {'form': form})

def deleteBowler(request):
    id = request.GET['id']
    bowler = Bowler.objects.get(id=id)
    bowler.delete()
    return redirect('showAll')

def updateBowler(request):
    id = request.GET['id']
    bowler = Bowler.objects.get(id=id)
    form = BowlerForm(instance=bowler)
    if request.method == 'POST':
        form = BowlerForm(request.POST, instance=bowler)
        if form.is_valid():
            form.save()
            return redirect('showAll')
    return render(request, 'updateForm.html', {'form': form})