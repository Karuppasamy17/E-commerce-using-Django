from django.shortcuts import render,redirect
from . models import *
from django.contrib import messages
from django.http import HttpResponse,JsonResponse
from website.forms import CustomUserForm
from django.contrib.auth import login,authenticate,logout
import json

def home(request):
    category=Category.objects.filter(status=False)
    products=Product.objects.filter(trending=1)
    return render(request,"index.html",{"products":products,"category":category})

def register(request):
    form=CustomUserForm()
    if request.method=='POST':
        form=CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Registeration success')
            return redirect('/login')
    return render(request,"register.html",{'form':form})

def login_page(request):
    if request.user.is_authenticated:
        return redirect('/')
    else:
        if request.method=='POST':
            name=request.POST.get('username')
            password=request.POST.get('password')
            user=authenticate(request,username=name,password=password)
            if user is not None:
                login(request,user)
                messages.success(request,"Logged in Successfully")
                return redirect('/')
            else:
                messages.error(request,"Invalid username or password")
                return redirect('/login')
    return render(request,"login.html")


def user_info(request,name,email):
    user =  User.objects.get(username=name, email=email)
    user_info=User_info.objects.filter(user=user).first()
    if request.method == "POST":
        first_name = request.POST.get("FirstName")
        second_name = request.POST.get("SecondName")
        address = request.POST.get("Address")

        if user_info:
            user_info.firstName=first_name
            user_info.secondName=second_name
            user_info.address=address
            user_info.save()
        else:
            User_info.objects.create(
                user=user,
                firstName=first_name,
                secondName=second_name,
                address=address
            )

        return redirect(request.path)  

    return render(request, "user_info.html",{"username":name,"email":email,"user_info":user_info})


def logout_page(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request,"Logged out Successfully")
    return redirect('/')

def cart_page(request):
    if request.user.is_authenticated:
        Cart=cart.objects.filter(user=request.user,status=True)
        return render(request,"cart.html",{"cart":Cart})
    else:
        return redirect('/')
    
def wishlistviewpage(request):
    if request.user.is_authenticated:
        wishlist=Wishlist.objects.filter(user=request.user,status=True)
        return render(request,"wishlist.html",{"wishlist":wishlist})
    else:
        return redirect('/')

def remove_cart(request,cid):
    cartitem=cart.objects.get(id=cid)
    cartitem.status=False
    cartitem.save()
    return redirect('/cart')

def remove_wishlist(request,cid):
    wishlist_item=Wishlist.objects.get(id=cid)
    wishlist_item.status=False
    wishlist_item.save()
    return redirect('/wishlistviewpage')
    
def collections(request):
    category=Category.objects.filter(status=0)
    return render(request,"collections.html",{"category":category})

def collectionsview(request,name):
    category=Category.objects.filter(name=name,status=0).first()
    if category:
        products=Product.objects.filter(Category=category)
        return render(request,"products/index.html",{"products":products,"category_name":name})
    else:
        messages.warning(request,"No such category found")
        return redirect('collections')

def product_details(request,cname,pname):
    category=Category.objects.filter(name=cname,status=0)
    if category:
        products=Product.objects.filter(name=pname,status=0).first()
        if products:
            return render(request,"products/product_details.html",{"products":products,"category_name":cname,"product_name":pname})
        else:
            messages.warning(request,"No such product found")
            return redirect('collectionsview')
    else:
        messages.warning(request,"No such category found")
        return redirect('collections')
    
def addtowishlist(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data=json.load(request)
            product_id=data['pid']
            product=Product.objects.get(id=product_id)
            wishlist_item=Wishlist.objects.filter(user=request.user.id,product=product).first()
            if wishlist_item:
                if not wishlist_item.status:
                    wishlist_item.status=True
                    wishlist_item.save()
                    return JsonResponse({'status':'Product added to Wishlist', 'redirect': '/wishlistviewpage'},status=200)
                else:
                    return JsonResponse({'status':'Product already in Wishlist'},status=200)
            else:
                    Wishlist.objects.create(user=request.user,product_id=product_id)
                    return JsonResponse({'status':'Product added to Wishlist', 'redirect': '/wishlistviewpage'},status=200)
        else:
            return JsonResponse({'status':'Login to add wishlist'},status=200)
    else:
        return JsonResponse({'status':'Invalid Access'}, status=200)
    
def addtocart(request):
    if request.headers.get('x-requested-with')=='XMLHttpRequest':
        if request.user.is_authenticated:
            data=json.load(request)
            product_qty=int(data['product_qty'])
            product_id=data['pid']
            product=Product.objects.get(id=product_id)
            cart_items=cart.objects.filter(user=request.user.id,product=product).first()
            if cart_items:
                if not cart_items.status:
                    cart_items.status=True
                    cart_items.save()
                    return JsonResponse({'status':'Product added to cart', 'redirect': '/cart'},status=200)
                else:
                    return JsonResponse({'status':'Product already in cart'},status=200)
            else:
                if product.quantity>=product_qty:
                    cart.objects.create(user=request.user,product_id=product_id,product_qty=product_qty)
                    return JsonResponse({'status':'Product added to cart', 'redirect': '/cart'},status=200)
                else:
                    return JsonResponse({'status':'Product stock not available'},status=200)
           
    else:
        return JsonResponse({'status':'Invalid Access'}, status=200)
    
