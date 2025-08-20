from django.contrib import admin
from .models import Genre, Book, Comment

from django.utils.safestring import mark_safe



@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'views', 'created', 'updated', 'category', 'published', 'get_image')
    list_display_links = ('id', 'name')
    list_filter = ('category', 'published', )
    list_editable = ('category', 'published')
    search_fields = ('name',)
    list_per_page = 2
    # readonly_fields = ('views',)

    def get_image(self, obj):
        if obj.image:
            return mark_safe(f'<img src = "{obj.image.url}" width = "60px">')
        return '-'
    get_image.short_description = "Rasm"

# @admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'author', 'genre', 'published_date')
    list_filter = ('genre',)
    search_fields = ('title', 'author')

    class CommentInline(admin.TabularInline):
        model = Comment
        extra = 1

    inlines = [
        CommentInline
    ]









admin.site.register(Book, BookAdmin)