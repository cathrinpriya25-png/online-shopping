from django.urls import path
from .import views

urlpatterns=[
    path('',views.index,name='index'),
    path('new-arrivals/', views.new_arrivals_page, name='new_arrivals_page'),
    path('top-selling/', views.top_selling_page, name='top_selling_page'), 
    path('products/', views.all_products_page, name='all_products'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    # path('checkout/',views.checkout,name='checkout'),
    path('checkout/', views.checkout, name='checkout'),

]