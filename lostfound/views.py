
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .forms import StudentRegisterForm, ItemForm
from .models import Item




def home(request):
    total_items = Item.objects.count()
    lost_items = Item.objects.filter(status='Lost').count()
    found_items = Item.objects.filter(status='Found').count()

    recent_items = Item.objects.all().order_by(
        '-date_reported'
    )[:5]

    context = {
        'total_items': total_items,
        'lost_items': lost_items,
        'found_items': found_items,
        'recent_items': recent_items,
    }

    return render(request, 'home.html', context)



def student_register(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('student_dashboard')
    else:
        form = StudentRegisterForm()

    return render(request, 'register.html', {'form': form})


def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('student_dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'login.html')


def student_logout(request):
    logout(request)
    return redirect('student_login')


@login_required
def student_dashboard(request):
    return render(request, 'student_dashboard.html')


def item_list(request):
    items = Item.objects.all()
    return render(request, 'items.html', {'items': items})


@login_required
def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('item_list')
    else:
        form = ItemForm()

    return render(request, 'add_item.html', {'form': form})
def item_list(request):
    items = Item.objects.all().order_by('-date_reported')

    search = request.GET.get('search')

    if search:
        items = items.filter(item_name__icontains=search)

    return render(request, 'item_list.html', {'items': items})
