from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


#Custom user registration form
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=False)


    class meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            # add bootstrap class to all form fields
            for field in self.fields.values():
                field.widget.attr.update({'class': 'form-control'})
            