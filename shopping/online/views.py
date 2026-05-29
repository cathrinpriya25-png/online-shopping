# from django.shortcuts import render
# from .models import Post
# # Create your views here.
# def index(request):
#       new_arrivals = Post.objects.order_by('-created_at')[:8]
#        top_selling = Post.objects.order_by('-rating')[:8]
#     # posts=Post.objects.all().order_by('-created_at')
#     return render(request,'online/index.html',
#     # {'posts':posts}
#     {"new_arrivals":new_arrivals,
#     "top_selling":top_selling,
#     })
from django.shortcuts import render, get_object_or_404
# from django.db.models import Q
from .models import Post
# import django.db.models import Q
from django.http import HttpResponse
# Create your views here.
def index(request):
    # new_arrivals = Post.objects.order_by('-created_at')[:4]
    # top_selling = Post.objects.order_by('-created_at')[4:8]
    new_arrivals = Post.objects.filter(is_new_arrival=True).order_by('-created_at')[:4]
    top_selling = Post.objects.filter(is_top_selling=True).order_by('-created_at')[:4]
    return render(
        request,
        'online/index.html',
        {
            "new_arrivals": new_arrivals,
            "top_selling": top_selling,
            # "posts": posts,   # uncomment if needed
        }
    )

def new_arrivals_page(request):
    new_arrivals = Post.objects.filter(is_new_arrival=True).order_by('-created_at')
    return render(
        request,
        'online/new_arrivals_page.html',
        {"new_arrivals": new_arrivals}
    )

def top_selling_page(request):
    top_selling = Post.objects.filter(is_top_selling=True).order_by('-created_at')  # all top selling
    return render(
        request,
        'online/top_selling_page.html',
        {"top_selling": top_selling}
    )

# views.py
def all_products_page(request):
    products = Post.objects.all().order_by('-created_at')
    return render(request, 'online/all_products_page.html', {"products": products})

def product_detail(request, id):
    product = get_object_or_404(Post, id=id)
    return render(request, 'online/product_detail.html', {'product': product})

# def all_product_page(request):
#     products=Post.objects.all()

#      # Get filter values from request
#     selected_categories = request.GET.getlist("category")
#     selected_types = request.GET.getlist("type")
#     selected_sizes = request.GET.getlist("size")
#     selected_brands = request.GET.getlist("brand")
#     selected_colors = request.GET.getlist("color")
#     selected_price = request.GET.get("price")

#     # 🔹 Debug: print what Django receives
#     print("GET Data:", request.GET)
#     print("Categories:", selected_categories)
#     print("Types:", selected_types)
#     print("Sizes:", selected_sizes)
#     print("Brands:", selected_brands)
#     print("Colors:", selected_colors)
#     print("Price:", selected_price)

#     #category
#     # selected_categories=request.GET.getlist("category")
#     if selected_categories:
#         products=products.filter(category__in=selected_categories)

#     #type
#     # selected_types=request.GET.getlist("type")
#     if selected_types:
#         products=products.filter(type__in=selected_types)

#     #size
#     # selected_sizes = request.GET.getlist("size")
#     if selected_sizes:
#         products = products.filter(size__in=selected_sizes)

#     # brands
#     # selected_brands = request.GET.getlist("brand")
#     if selected_brands:
#         products = products.filter(brand__in=selected_brands)

#     # colors
#     # selected_colors = request.GET.getlist("color")
#     if selected_colors:
#         products = products.filter(color__in=selected_colors)

#     # price
#     # selected_price = request.GET.get("price")
#     if selected_price:
#         try:
#             selected_price=float(selected_price)
#             products = products.filter(price__lte=float(selected_price))
#         except ValueError:
#             selected_price=None

#     return render(request,'online/all_products_page.html',
#     {
#         "products":products,
#         "selected_categories":selected_categories,
#         "selected_types":selected_types,
#         "selected_sizes": selected_sizes,
#         "selected_brands": selected_brands,
#         "selected_colors": selected_colors,
#         "selected_price": selected_price,
#     })

# views.py

def all_products_page(request):
    products = Post.objects.all()

    # if request.resolver_match.url_name == "top_selling_page":
    #     products = products.filter(is_top_selling=True)
    # elif request.resolver_match.url_name == "new_arrivals_page":
    #     products = products.filter(is_new_arrival=True)

    # if 'new_arrival' in request.GET:
    #     products = products.filter(is_new_arrival=True)
    # if 'top_selling' in request.GET:
    #     products = products.filter(is_top_selling=True)

    # show_new = request.GET.get('new_arrival')
    # show_top = request.GET.get('top_selling')

    # if show_new:
    #     products = products.filter(is_new_arrival=True)
    # if show_top:
    #     products = products.filter(is_top_selling=True)
    # Get filters from GET request
    selected_categories = request.GET.getlist('category')
    selected_types = request.GET.getlist('type')
    selected_sizes = request.GET.getlist('size')
    selected_brands = request.GET.getlist('brand')
    selected_colors = request.GET.getlist('color')
    selected_price = request.GET.get('price')

    # filters=Q()
    # Apply filters
    if selected_categories:
        products = products.filter(category__in=selected_categories)

    if selected_types:
        products = products.filter(type__in=selected_types)

    if selected_sizes:
        products = products.filter(size__in=selected_sizes)

    if selected_brands:
        products = products.filter(brand__in=selected_brands)

    if selected_colors:
        products = products.filter(color__in=selected_colors)

    if selected_price:
        try:
            selected_price = float(selected_price)
            products = products.filter(price__lte=selected_price)
        except ValueError:
            selected_price = None

    products = products.order_by('-is_new_arrival', '-is_top_selling', '-created_at')
    return render(request, 'online/all_products_page.html', {
        "products": products,
        "selected_categories": selected_categories,
        "selected_types": selected_types,
        "selected_sizes": selected_sizes,
        "selected_brands": selected_brands,
        "selected_colors": selected_colors,
        "selected_price": selected_price,
    })

   

def checkout(request):
    if request.method == "POST":
        return HttpResponse("<script>alert('Order is placed'); window.location='/';</script>")
    return render(request, 'online/checkout.html')


