from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Photo
from .forms import PhotoForm

def gallery(request):
    photos = Photo.objects.all()
    return render(request, 'gallery/gallery.html', {'photos': photos})

@login_required
@user_passes_test(lambda u: u.is_staff)
def add_photo(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.user = request.user
            photo.save()
            return redirect('gallery')
    else:
        form = PhotoForm()
    return render(request, 'dashboard/add_photo.html', {'form': form})

@login_required
@user_passes_test(lambda u: u.is_staff)
def edit_photo(request, photo_id):
    photo = get_object_or_404(Photo, id=photo_id)
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            return redirect('gallery')
    else:
        form = PhotoForm(instance=photo)
    return render(request, 'gallery/edit_photo.html', {'form': form, 'photo': photo})

@login_required
@user_passes_test(lambda u: u.is_staff)
def delete_photo(request, photo_id):
    photo = get_object_or_404(Photo, id=photo_id)
    if request.method == 'POST':
        photo.delete()
        return redirect('gallery')
    return render(request, 'gallery/delete_photo_confirm.html', {'photo': photo})
