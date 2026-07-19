from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.shortcuts import redirect, render


from .forms import LoginForm, RegisterForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        # AuthenticationForm uses `username` field in POST; we map email to username via the form.
        form.fields['username'].label = 'Email'

        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Welcome back!')
            return redirect('dashboard_home')
        messages.error(request, 'Invalid email or password.')
    else:
        form = LoginForm()
        # Keep UI consistent with template: it uses `name="email"`.
        # We will accept that by renaming data before form binding.
        # (On GET, nothing to do.)

    # Template expects fields named: email + password
    # AuthenticationForm expects: username + password.
    # We support both by using LoginForm's AuthenticationForm base and aligning template below.
    return render(request, 'accounts/login.html', {'form': form})


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('dashboard_home')
        messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('dashboard_home')


