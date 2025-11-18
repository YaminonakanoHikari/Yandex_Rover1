from django.shortcuts import render, get_object_or_404, redirect
from .models import Rover
from .forms import RoverForm

def home(request):
    # простая главная: пара слов и картинка (можно взять первый ровер или статичную картинку)
    featured = Rover.objects.first()
    return render(request, 'rovers/home.html', {'featured': featured})

def rover_list(request):
    rovers = Rover.objects.order_by('-created_at')
    return render(request, 'rovers/rover_list.html', {'rovers': rovers})

def rover_detail(request, pk):
    rover = get_object_or_404(Rover, pk=pk)
    return render(request, 'rovers/rover_detail.html', {'rover': rover})

def rover_add(request):
    if request.method == 'POST':
        form = RoverForm(request.POST, request.FILES)
        if form.is_valid():
            rover = form.save()
            return redirect(rover.get_absolute_url())
    else:
        form = RoverForm()
    return render(request, 'rovers/rover_form.html', {'form': form})

