from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('register',views.register, name='register'),
    path('login',views.login_page, name='login'),
    path('user_info/<str:name>/<str:email>',views.user_info, name='user_info'),
    path('logout',views.logout_page, name='logout'),
    path('cart',views.cart_page, name='cart'),
    path('wishlist',views.addtowishlist, name='wishlist'),
    path('remove_cart/<str:cid>',views.remove_cart, name='remove_cart'),
    path('remove_wishlist/<str:cid>',views.remove_wishlist, name='remove_wishlist'),
    path('wishlistviewpage',views.wishlistviewpage,name='wishlistviewpage'),
    path('collections',views.collections,name='collections'),
    path('collections/<str:name>',views.collectionsview,name='collections'),
    path('collections/<str:cname>/<str:pname>',views.product_details,name='product_details'),
    path('addtocart',views.addtocart, name='addtocart'),
]