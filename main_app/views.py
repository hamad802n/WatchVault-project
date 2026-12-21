from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from .models import Watch, Listing, ServiceRecord
from .forms import WatchForm, SignUpForm, ListingForm, ServiceRecordForm


def home(request):
    return render(request, 'home.html')


def guide(request):
    return render(request,'guide.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/dashboard')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/dashboard')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def dashboard(request):
    watches = Watch.objects.filter(owner=request.user).count()
    listings = Listing.objects.filter(seller=request.user, status='active').count()
    return render(request, 'dashboard.html',{'watches':watches,'listings':listings})


@login_required
def watch_list(request):
    watches = Watch.objects.filter(owner=request.user)
    return render(request,'watch_list.html',{'watches':watches})


@login_required
def watch_details(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    services = ServiceRecord.objects.filter(watch=watch)
    return render(request,'watch_details.html',{'watch':watch,'services':services})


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
    else:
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


def listing_list(request):
    listings = Listing.objects.filter(status='active')
    return render(request,'listing_list.html',{'listings':listings})


def listing_details(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if listing.status == 'closed' and listing.seller != request.user and not request.user.is_staff:
        return redirect('/listings')
    return render(request,'listing_details.html',{'listing':listing})


@login_required
def listing_create(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    if request.method == 'POST':
        form = ListingForm(request.POST)
        if form.is_valid():
            form.instance.seller = request.user
            form.instance.watch = watch
            form.save()
            return redirect('/listings')
    else:
        form = ListingForm()
    return render(request,'listing_form.html',{'form':form,'watch':watch})


@login_required
def close_listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if listing.seller == request.user or request.user.is_staff:
        listing.status = 'closed'
        listing.save()
    return redirect('/listings')


@login_required
def delete_listing(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    if listing.seller == request.user or request.user.is_staff:
        listing.delete()
    return redirect('/listings')


@login_required
def add_service(request, watch_id):
    watch = Watch.objects.get(id=watch_id)
    if watch.owner != request.user:
        return redirect('/watches')
    if request.method == 'POST':
        form = ServiceRecordForm(request.POST)
        if form.is_valid():
            form.instance.watch = watch
            form.save()
            return redirect(f'/watches/{watch.id}')
    else:
        form = ServiceRecordForm()
    return render(request,'service_form.html',{'form':form,'watch':watch})


@login_required
def delete_service(request, watch_id, service_id):
    service = ServiceRecord.objects.get(id=service_id)
    if service.watch.owner != request.user:
        return redirect('/watches')
    service.delete()
    return redirect(f'/watches/{watch_id}')