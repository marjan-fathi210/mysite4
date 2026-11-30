from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'accounts'

urlpatterns = [
    # مسیرهای قبلی شما (login, logout, signup)
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),

    path('password_reset/', auth_views.PasswordResetView.as_view(
        template_name='accounts/password_reset.html', # مسیر فایل HTML شما طبق تصویر
        success_url='/accounts/password_reset/done/',
        email_template_name='registration/password_reset_email.txt',
        html_email_template_name='registration/password_reset_email.html',
        subject_template_name='registration/password_reset_subject.txt'
    ), name='password_reset'),

    # ۲. صفحه اطلاع‌رسانی ارسال لینک به ایمیل
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='accounts/password_reset_done.html'
    ), name='password_reset_done'),

    # ۳. صفحه تنظیم رمز جدید (لینکی که کاربر در ایمیل دریافت می‌کند)
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='accounts/password_reset_confirm.html',
        success_url='/accounts/password_reset/complete/'
    ), name='password_reset_confirm'),

    # ۴. صفحه موفقیت نهایی پس از تغییر رمز
    path('password_reset/complete/', auth_views.PasswordResetCompleteView.as_view(
        template_name='accounts/password_reset_complete.html'
    ), name='password_reset_complete'),
]