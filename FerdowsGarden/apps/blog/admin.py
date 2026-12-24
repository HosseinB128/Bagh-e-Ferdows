from django.contrib import admin
from .models import Author, ArticleGroup, Article, ArticleGallery

# ---------------------------------------------------------------------------

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'family', 'email')
    search_fields = ('name', 'family')

# ---------------------------------------------------------------------------
@admin.register(ArticleGroup)
class ArticleGroupAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)

# ---------------------------------------------------------------------------
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'show_authors', 'register_date', 'is_active')
    search_fields = ('title', 'authors__name', 'authors__family')
    list_filter = ('is_active',)
    filter_horizontal = ('authors',)

    @admin.display(description='نویسندگان')
    def show_authors(self, obj):
        return '، '.join(f'{author.name} {author.family}' for author in obj.authors.all())

# ---------------------------------------------------------------------------
@admin.register(ArticleGallery)
class ArticleGalleryAdmin(admin.ModelAdmin):
    list_display = ('article', 'image')
    search_fields = ('article__title',)
