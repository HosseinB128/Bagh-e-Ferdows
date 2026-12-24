from django.db import migrations, models


def copy_author_to_authors(apps, schema_editor):
    Article = apps.get_model('blog', 'Article')
    for article in Article.objects.all():
        article.authors.add(article.author_id)


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0002_alter_article_main_img_alter_article_pdf_file_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='article',
            name='authors',
            field=models.ManyToManyField(related_name='articles', to='blog.author', verbose_name='نویسندگان'),
        ),
        migrations.RunPython(copy_author_to_authors),
        migrations.RemoveField(
            model_name='article',
            name='author',
        ),
    ]