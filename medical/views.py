from django.shortcuts import render, redirect
from medical.models import *
from medical.forms import ContactForm
from django.contrib import messages

# Create your views here.


def home(request):
    form = ContactForm()

    if request.method == "POST":
        print(request.POST)

    return render(request, 'main/home.html', {'form':form})


def about(request):
    form = ContactForm()

    return render(request, 'main/about.html',{'form':form})



def services(request):
    form = ContactForm()

    return render(request, 'main/services.html',{'form':form})


def blog(request):
    form = ContactForm()

    return render(request, 'main/news.html',{'form':form})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'We have received your request, we will contact you shortly!')
    else:
        form = ContactForm()
    return render(request, 'main/contact.html', {'form': form})


def career(request):
    form = ContactForm()

    careers = Career.objects.all()

    return render(request, 'main/career.html',{'careers':careers, 'form':form})



def appointment(request):
    form = ContactForm()


    return render(request, 'main/appointment.html',{'form':form})



def room_book(request):
    if request.method == 'POST':
        image = request.FILES.get('image')
        staff_id = request.POST.get('staff_id')
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        location = request.POST.get('country')
        description = request.POST.get('description')
        check_in = request.POST.get('check_in')

        staff_ids = ['UHS585748UK', 'UHS524748UK', 'UHS585767UK']

        if staff_id not in staff_ids:
            messages.error('Enter a Valid Staff ID')
            return redirect('room_book')

        room = Room.objects.create(
            em_image=image,
            staff_ID=staff_id,
            full_name=full_name,
            email=email,
            location=location,
            description=description,
            check_in=check_in

        )
        return redirect('home')

    return render(request, 'main/room.html')