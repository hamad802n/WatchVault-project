from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from .models import Watch
from .forms import WatchForm


def home(request):
    return render(request, 'home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


@login_required
def watch_list(request):
    watches = Watch.objects.filter(owner=request.user)
    return render(request,'watch_list.html',{'watches':watches})


@login_required
def watch_details(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    return render(request,'watch_details.html',{'watch':watch})


@login_required
def update_watch(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    if request.method == 'POST':
        form = WatchForm(request.POST, instance=watch)
        if form.is_valid():
            form.save()
            return redirect('/watches')
    form = WatchForm(instance=watch)
    return render(request,'watch_form.html',{'form':form})


@login_required
def delete_watch(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    watch.delete()
    return redirect('/watches')


from django.views.generic import CreateView

class WatchCreateView(LoginRequiredMixin,CreateView):
    model = Watch
    template_name = 'watch_form.html'
    form_class = WatchForm
    success_url = '/watches/'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)
