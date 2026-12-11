from django.db import models

#------------------------------------------------------------------------------------------------------------------
class VisitorGroup(models.Model):
    title = models.CharField(max_length=100, verbose_name = 'عنوان گروه')

    class Meta:
        verbose_name = 'گروه بازدیدکننده'
        verbose_name_plural = 'گروه های بازدیدکننده'
    
    def __str__(self):
        return self.title

#------------------------------------------------------------------------------------------------------------------
class Place(models.Model):
    title = models.CharField(max_length=200, verbose_name = 'نام مکان')
    original_image =models.ImageField(upload_to='images/places/', verbose_name = 'تصویر اصلی', default='images/nophoto.png')
    visiting_hour = models.CharField(max_length=100, verbose_name = 'ساعات بازدید')
    visiting_day = models.CharField(max_length=100, verbose_name = 'روزهای بازدید')
    rules_regulations = models.TextField(max_length=1000,verbose_name = 'قوانین و مقررات',blank = True)
    information = models.TextField(max_length=1000, verbose_name = 'اطلاعات بیشتر', blank = True)
    register_date = models.DateTimeField(auto_now_add=True, verbose_name = 'تاریخ ثبت')
    
    class Meta:
        verbose_name = 'مکان'
        verbose_name_plural = 'مکان ها'
    
    def __str__(self):
        return self.title

#------------------------------------------------------------------------------------------------------------------
class TicketPrice(models.Model):
    visitor_group = models.ForeignKey(VisitorGroup, on_delete=models.CASCADE, verbose_name = 'گروه بازدیدکننده')
    place = models.ForeignKey(Place, on_delete=models.CASCADE, verbose_name = 'مکان')
    price = models.PositiveIntegerField(verbose_name='قیمت')
    
    class Meta:
        verbose_name = 'بلیط'
        verbose_name_plural = 'بلیط ها'
    
    def __str__(self):
        return f"{self.visitor_group} - {self.place} - {self.price}"

