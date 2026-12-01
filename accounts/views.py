from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView

from .forms import ProfileForm, RegistrationForm
from .models import Profile


class RegisterView(SuccessMessageMixin, CreateView):
    """Register a new user account."""

    form_class = RegistrationForm
    template_name = 'accounts/register.html'
    success_url = reverse_lazy('login')
    success_message = 'Account created. Please sign in.'

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('book_list')
        return super().dispatch(request, *args, **kwargs)


class ProfileView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    """View and update the authenticated user's profile."""

    form_class = ProfileForm
    template_name = 'accounts/profile.html'
    success_url = reverse_lazy('profile')
    success_message = 'Profile updated.'

    def get_object(self, queryset=None):
        profile_instance, _ = Profile.objects.get_or_create(user=self.request.user)
        return profile_instance
