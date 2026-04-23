from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from pages.models import Biography
from gallery.models import Photo
from contacts.models import ContactMessage
from gallery.forms import PhotoForm
from pages.forms import BiographyForm


@login_required
def dashboard_home(request):
    if not request.user.is_staff:
        return redirect('/')
    bios = Biography.objects.all()
    photos = Photo.objects.all()
    messages = ContactMessage.objects.all()
    return render(request, 'dashboard/home.html', {
        'bios': bios,
        'photos': photos,
        'messages': messages,
    })

@login_required
def add_photo(request):
    if not request.user.is_staff:
        return redirect('/')
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('dashboard_home')
    else:
        form = PhotoForm()
    return render(request, 'dashboard/add_photo.html', {'form': form})

@login_required
def messages_view(request):
    if not request.user.is_staff:
        return redirect('/')
    messages = ContactMessage.objects.all()
    return render(request, 'dashboard/messages.html', {'messages': messages})

@login_required
def approve_message(request, message_id):
    if not request.user.is_staff:
        return redirect('/')
    msg = get_object_or_404(ContactMessage, id=message_id)
    msg.approved = True
    msg.save()
    return redirect('messages')

@login_required
def reject_message(request, message_id):
    if not request.user.is_staff:
        return redirect('/')
    msg = get_object_or_404(ContactMessage, id=message_id)
    msg.approved = False
    msg.save()
    return redirect('messages')

@login_required
def edit_bio(request):
    if not request.user.is_staff:
        return redirect('/')
    bio, created = Biography.objects.get_or_create(id=1)
    if request.method == 'POST':
        form = BiographyForm(request.POST, instance=bio)
        if form.is_valid():
            form.save()
            return redirect('dashboard_home')
    else:
        form = BiographyForm(instance=bio)
    return render(request, 'dashboard/edit_bio.html', {'form': form})

@login_required
def dashboard_stats(request):
    if not request.user.is_staff:
        return redirect('/')
    total_photos = Photo.objects.count()
    total_messages = ContactMessage.objects.count()
    approved_messages = ContactMessage.objects.filter(approved=True).count()
    return render(request, 'dashboard/stats.html', {
        'total_photos': total_photos,
        'total_messages': total_messages,
        'approved_messages': approved_messages,
    })


@staff_member_required
def dashboard_stats(request):
    total_photos = Photo.objects.count()
    total_messages = ContactMessage.objects.count()
    approved_messages = ContactMessage.objects.filter(approved=True).count()
    pending_messages = ContactMessage.objects.filter(approved=False).count()

    context = {
        'total_photos': total_photos,
        'total_messages': total_messages,
        'approved_messages': approved_messages,
        'pending_messages': pending_messages,
    }

    return render(request, 'dashboard/stats.html', context)
