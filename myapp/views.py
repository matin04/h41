from .forms import *
from .models import *
from django.views.generic import TemplateView, DetailView, UpdateView, ListView, CreateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = "register.html"
    success_url = reverse_lazy("login")


class Base(TemplateView):
    template_name = 'base.html'


class Login(LoginView):
    template_name = 'login.html'
    next_page = reverse_lazy('profile')


class Logout(LogoutView):
    next_page = reverse_lazy('login')
    


class ProfileView(LoginRequiredMixin, DetailView):
    model = Profile
    template_name = 'profile.html'

    def get_object(self):
        profile, created = Profile.objects.get_or_create(user=self.request.user)
        return profile


class EditProfileView(LoginRequiredMixin, UpdateView):
    model = Profile
    form_class = ProfileForm
    template_name = 'edit_profile.html'
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user.profile

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user  
        return kwargs



class ActivityLogView(LoginRequiredMixin, ListView):
    model = ActivityLog
    template_name = 'logs.html'
    context_object_name = 'logs'
    ordering = ['-timestamp']

    def get_queryset(self):
        queryset = ActivityLog.objects.filter(user=self.request.user).order_by('-timestamp')
        action = self.request.GET.get('action') 
        if action:
            queryset = queryset.filter(action=action)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['actions'] = ActivityLog.objects.values_list('action', flat=True).distinct()
        return context


class ProductCreateView(CreateView):
    model = Product
    template_name = 'cr_pr.html'
    success_url = reverse_lazy('create')


class ProductListView(ListView):
    model = Product
    template_name = 'product_list,htl'
    context_object_name = 'products'


class ProductUpdateView(UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'cr_product,html'
    success_url = reverse_lazy('product_list')


class ProductDeleteViews(DeleteView):
    model =  Product
    success_url = reverse_lazy('product_list')


class DetailView(DeleteView):
    name = Product 
    template_name = 'product_detail.html'
    context_object_name = 'product'