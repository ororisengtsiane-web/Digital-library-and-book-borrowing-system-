from django.contrib import admin
from .models import Author, AuthorProfile, Category, Publisher, Book


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name", "country")


@admin.register(AuthorProfile)
class AuthorProfileAdmin(admin.ModelAdmin):
    list_display = ("author",)
    search_fields = ("author__name",)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name", "country")


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "isbn",
        "genre",
        "is_available",
        "borrowed_count",
        "rating",
    )

    list_filter = (
        "genre",
        "is_available",
        "language",
        "rating",
    )

    search_fields = (
        "title",
        "isbn",
        "author__name",
    )

    filter_horizontal = ("categories", "co_authors")

    readonly_fields = ("created_at", "updated_at")

    list_per_page = 20

    ordering = ("title",)
