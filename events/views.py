from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import SignUpForm, ProfileForm, WorkshopForm, ProposalForm
from .models import Workshop, Profile, WorkshopProposal

def home(request):
    featured = Workshop.objects.filter(session_date__gte=timezone.localdate())[:3]
    return render(request, "events/home.html", {"featured": featured, "workshop_count": Workshop.objects.count()})

def workshop_list(request):
    qs = Workshop.objects.filter(session_date__gte=timezone.localdate())
    paginator = Paginator(qs, 5)
    page_obj = paginator.get_page(request.GET.get("page"))
    return render(request, "events/workshop_list.html", {"page_obj": page_obj})

def workshop_detail(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk)
    return render(request, "events/workshop_detail.html", {"workshop": workshop})

def signup(request):
    if request.user.is_authenticated:
        return redirect("workshop_list")
    if request.method == "POST":
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            profile = Profile.objects.create(user=user)
            if form.cleaned_data.get("photo"):
                profile.photo = form.cleaned_data["photo"]
                profile.save()
            login(request, user)
            messages.success(request, "Your account has been created.")
            return redirect("workshop_list")
    else:
        form = SignUpForm()
    return render(request, "events/signup.html", {"form": form})

@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile photo updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile_obj)
    return render(request, "events/profile.html", {"form": form, "profile_obj": profile_obj})

@login_required
def workshop_create(request):
    if request.method == "POST":
        form = WorkshopForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.created_by = request.user
            item.full_clean()
            item.save()
            messages.success(request, "Workshop created successfully.")
            return redirect("workshop_detail", pk=item.pk)
    else:
        form = WorkshopForm()
    return render(request, "events/workshop_form.html", {"form": form, "heading": "Create a workshop"})

@login_required
def workshop_update(request, pk):
    item = get_object_or_404(Workshop, pk=pk)
    if item.created_by != request.user and not request.user.is_staff:
        messages.error(request, "You do not have permission to edit this workshop.")
        return redirect("workshop_detail", pk=pk)
    if request.method == "POST":
        form = WorkshopForm(request.POST, instance=item)
        if form.is_valid():
            updated = form.save(commit=False)
            updated.full_clean()
            updated.save()
            messages.success(request, "Workshop updated.")
            return redirect("workshop_detail", pk=pk)
    else:
        form = WorkshopForm(instance=item)
    return render(request, "events/workshop_form.html", {"form": form, "heading": "Edit workshop"})

@login_required
def workshop_delete(request, pk):
    item = get_object_or_404(Workshop, pk=pk)
    if item.created_by != request.user and not request.user.is_staff:
        messages.error(request, "You do not have permission to delete this workshop.")
        return redirect("workshop_detail", pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Workshop deleted.")
        return redirect("workshop_list")
    return render(request, "events/workshop_confirm_delete.html", {"workshop": item})

@login_required
def proposal_create(request):
    if request.method == "POST":
        form = ProposalForm(request.POST)
        if form.is_valid():
            proposal = form.save(commit=False)
            proposal.submitted_by = request.user
            proposal.full_clean()
            proposal.save()
            messages.success(request, "Your workshop proposal has been submitted for review.")
            return redirect("workshop_list")
    else:
        form = ProposalForm()
    return render(request, "events/proposal_form.html", {"form": form})
