from django.db import models

#-----------------------------------------------------------------------------------------------------------------

class Message(models.Model):
    full_name = models.CharField(max_length=100, verbose_name="نام و نام خانوادگی")
    email = models.EmailField(verbose_name="ایمیل")
    title_message = models.CharField(max_length=100, verbose_name="عنوان پیام")
    message = models.TextField(max_length=500,verbose_name="متن پیام")
    register_date = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")
    is_seen = models.BooleanField(default=False, verbose_name="دیده شده/نشده")
    
    class Meta:
        verbose_name = "پیام"
        verbose_name_plural = "پیام ها"
    
    def __str__(self):
        return f'{self.full_name} - {self.title_message}'

#-----------------------------------------------------------------------------------------------------------------
class Contact(models.Model):
    phone = models.CharField(max_length=30, verbose_name="تلفن")
    email = models.EmailField(verbose_name="ایمیل")
    address = models.TextField(verbose_name="آدرس")
    
    class Meta:
        verbose_name = "تماس"
        verbose_name_plural = "تماس ها"
    
    def __str__(self):
        return self.phone
