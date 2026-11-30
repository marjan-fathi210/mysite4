from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User  # یا مدل کاربر سفارشی شما
from django.contrib.auth.forms import AuthenticationForm


class CustomLoginForm(AuthenticationForm):
    # هر دو فیلد را اختیاری می‌کنیم
    username = forms.CharField(
        required=False, 
        widget=forms.TextInput(attrs={'placeholder': 'Username', 'class': 'form-control'})
    )
    email = forms.EmailField(
        required=False, 
        widget=forms.EmailInput(attrs={'placeholder': 'Email address', 'class': 'form-control'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'class': 'form-control'})
    )

    def clean(self):
        cleaned_data = super().clean()
        username = cleaned_data.get('username')
        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        # بررسی اینکه آیا کاربر حداقل یکی از موارد یوزرنیم یا ایمیل را وارد کرده است یا خیر
        if not username and not email:
            raise forms.ValidationError("لطفاً نام کاربری یا ایمیل خود را وارد کنید.")
            
        if not password:
            raise forms.ValidationError("لطفاً رمز عبور خود را وارد کنید.")

        return cleaned_data


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Required. Enter a valid email address.')

    class Meta(UserCreationForm.Meta):
        model = User  # اگر از مدل کاربر سفارشی استفاده می‌کنید، آن را اینجا قرار دهید
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user