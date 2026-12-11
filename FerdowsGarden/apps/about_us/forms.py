from django import forms
from .models import Message
import re
from django.core.exceptions import ValidationError

#--------------------------------------------------------------------
# **VLIDATORS**

def no_url(value):
    if re.search(r'(https?://|www\.)', value):
        raise ValidationError('لطفا آدرس اینترنتی وارد نکنید.')

def no_reapeted_characters(value):
    if re.search(r'(.)\1{3,}', value):
        raise ValidationError('لطفا از تکرار بیش از حد کاراکتر ها خوداری کنید.')

def letters_only(value):
    if not re.fullmatch(r'[آ-یa-zA-Z\s‌]+', value):
        raise ValidationError('لطفا فقط از حروف استفاده کنید.')

# --------------------------------------------------------------------


class MessageForm(forms.ModelForm):

    full_name = forms.CharField(max_length=100,validators=[no_url,letters_only,no_reapeted_characters])
    title_message = forms.CharField(max_length=100,validators=[no_url,no_reapeted_characters])
    message = forms.CharField(max_length=500,validators=[no_url,no_reapeted_characters])

    class Meta:
        model = Message
        fields = ['full_name', 'email', 'title_message', 'message']


    def clean_full_name(self):
        name = self.cleaned_data.get('full_name', '').strip()
        if len(name.split()) < 2:
            raise ValidationError('لطفاً نام و نام خانوادگی را با هم وارد کنید.')
        return name

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message.split()) < 3:
            raise ValidationError('متن پیام باید حداقل شامل ۳ کلمه باشد.')
        return message

    