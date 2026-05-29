from django.contrib import admin
from .models import Post,TopSellingPost,NewArrivalPost
# from .models import Post
# Register your models here.
# admin.site.register(Post)
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_new_arrival', 'is_top_selling', 'created_at')
    list_filter = ('is_new_arrival', 'is_top_selling', 'created_at')
    search_fields = ('title', 'content')
    list_editable = ('is_new_arrival', 'is_top_selling')

@admin.register(TopSellingPost)
class TopSellingPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(is_top_selling=True)

@admin.register(NewArrivalPost)
class NewArrivalPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(is_new_arrival=True)