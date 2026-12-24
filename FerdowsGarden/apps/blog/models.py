from django.db import models
from FerdowsGarden.utils import UploadTo
from django.utils import timezone

# ----------------------------------------------------------------------------
class Author(models.Model):
    name = models.CharField(max_length=100,verbose_name='نام')
    family = models.CharField(max_length=100,verbose_name='نام خانوادگی')
    degree = models.CharField(max_length=100,verbose_name='مدرك تحصیلی')
    job = models.CharField(max_length=100,verbose_name='شغل')
    email = models.EmailField(verbose_name='ایمیل')
    slug = models.SlugField(auto_created=True,verbose_name='اسلاگ')
    mobile = models.CharField(max_length=20,verbose_name='موبایل')
    is_active = models.BooleanField(default=False,verbose_name='وضعیت')

    class Meta :
        verbose_name = 'نویسنده'
        verbose_name_plural = 'نویسندگان'

    def __str__(self):
        return f'{self.name}\t{self.family}\t{self.email}'

# ----------------------------------------------------------------------------
class ArticleGroup(models.Model):
    title = models.CharField(max_length=100,verbose_name='عنوان گروه')

    class Meta :
        verbose_name = 'گروه مقاله'
        verbose_name_plural = 'گروه های مقاله'

    def __str__(self):
        return self.title

# ----------------------------------------------------------------------------
class Article(models.Model):
    article_group = models.ForeignKey(ArticleGroup,on_delete=models.CASCADE,verbose_name='گروه مقاله')
    title = models.CharField(max_length=200,verbose_name='عنوان')
    main_img = models.ImageField(upload_to=UploadTo('images/articles/main/'),verbose_name='تصویر اصلی مقاله')
    authors = models.ManyToManyField(Author,related_name='articles',verbose_name='نویسندگان')
    slug = models.SlugField(auto_created=True)
    short_text = models.TextField(verbose_name='متن کوتاه')
    abstract = models.TextField(verbose_name='چکیده')
    keywords = models.CharField(max_length=300,verbose_name='کلمات کلیدی')
    pdf_file = models.FileField(upload_to=UploadTo('files/article_pdf/'),verbose_name='فایل PDF مقاله')
    register_date = models.DateTimeField(auto_now_add=True,verbose_name='تاریخ ثبت مقاله')
    publication_date = models.DateTimeField(default=timezone.now,verbose_name='تاریخ انتشار مقاله')  
    update_date = models.DateTimeField(auto_now=True, verbose_name='تاریخ بروزرسانی مقاله')
    is_active = models.BooleanField(default=False,verbose_name='فعال/غیرفعال')
    view_count = models.PositiveIntegerField(default=0,verbose_name='تعداد بازدید')


    class Meta : 
        verbose_name = 'مقاله'
        verbose_name_plural = 'مقالات'

    def __str__(self):
        return f'{self.title}\t{self.register_date}'

# ----------------------------------------------------------------------------
class ArticleGallery(models.Model):
    article = models.ForeignKey(Article,on_delete=models.CASCADE,verbose_name='مقاله')
    image = models.ImageField(upload_to=UploadTo('images/articles/gallery/'),verbose_name='تصویر') 

    class Meta :
        verbose_name = 'تصویر مقاله'
        verbose_name_plural = 'تصاویر مقاله'

    def __str__(self):
        return self.article.title

# ---------------------------------------------------------------------------






    