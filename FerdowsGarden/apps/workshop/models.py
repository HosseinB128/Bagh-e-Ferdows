from django.db import models
from FerdowsGarden.utils import UploadTo
from django.utils import timezone

# --------------------------------------------------------------------------------
class WorkshopStatus(models.Model):
    title = models.CharField(max_length=100, verbose_name='عنوان وضعیت')

    class Meta:
        verbose_name = 'وضعیت کارگاه'
        verbose_name_plural = 'وضعیت های کارگاه'

    def __str__(self):
        return self.title

# --------------------------------------------------------------------------------
class Workshop(models.Model):
    title = models.CharField(max_length=200, verbose_name='عنوان کارگاه')
    main_img = models.ImageField(upload_to=UploadTo('images/workshops/main/'), verbose_name='تصویر اصلی کارگاه')
    date_time_workshop = models.DateTimeField(default=timezone.now, verbose_name='تاریخ و زمان برگزاری کارگاه')
    venue = models.CharField(max_length=200, verbose_name='محل برگزاری کارگاه')
    teacher = models.CharField(max_length=100, verbose_name='مدرس کارگاه')
    information = models.TextField(verbose_name='اطلاعات کارگاه')
    method_registration = models.CharField(max_length=300, verbose_name='نحوه ثبت نام کارگاه')
    workshop_report = models.TextField(verbose_name='متن گزارش کارگاه', blank=True)
    report_view_count = models.PositiveIntegerField(default=0, verbose_name='تعداد بازدید گزارش کارگاه')
    register_date = models.DateTimeField(default=timezone.now, verbose_name='تاریخ ثبت کارگاه')
    is_active = models.BooleanField(default=False, verbose_name='فعال/غیرفعال')
    status = models.ForeignKey(WorkshopStatus, on_delete=models.PROTECT, verbose_name='وضعیت کارگاه')

    class Meta :
        verbose_name = 'کارگاه'
        verbose_name_plural = 'کارگاه ها'

    def __str__(self) :
        return f'{self.title}\t{self.date_time_workshop}\t{self.venue}\t{self.teacher}\t{self.status}\t{self.is_active}'

# ---------------------------------------------------------------------------------
class WorkshopGallery(models.Model):
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, verbose_name='کارگاه')
    image = models.ImageField(upload_to=UploadTo('images/workshops/gallery/'), verbose_name='تصویر گالری کارگاه')

    class Meta:
        verbose_name = 'گالری کارگاه'
        verbose_name_plural = 'گالری های کارگاه'

    def __str__(self):
        return f'{self.workshop.title}\t{self.image}'