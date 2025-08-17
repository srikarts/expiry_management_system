from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Q
from .models import Product,ProductBatch,Sale

#Login view
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            return redirect('near_expiry')
        else:
            return render(request,'login.html',{'error':'Invalid username or password'})
    return render(request,'login.html')

#Add product and batch
@login_required
def add_product(request):
    if request.method == 'POST':
        name = request.POST['name']
        price = request.POST['price']
        quantity = request.POST['quantity']
        cost_price = request.POST['cost_price']
        arr_date = request.POST['arr_date']
        expiry_date = request.POST['expiry_date']
        
        
        product,created = Product.objects.get_or_create(name=name,price=price) #Used _or_create because if product doesn't exist it automatically creates a product reducing code for rewriting new product creation
        
        ProductBatch.objects.create(       #Add the new batch for that product
            product = product,
            quantity = quantity,
            arr_date = arr_date,
            expiry_date = expiry_date,     
            cost_price = cost_price       
        )
        
        product.price = price   #update the price for reference
        product.save()
        
        return redirect('near_expiry')
    return render(request,'add_product.html')

#Sell the product
@login_required
def sell_product(request):
    if request.method=='POST':
        batch_id = request.POST['batch_id']
        qty_sold = int(request.POST['quantity_sold'])
        batch = ProductBatch.objects.get(id=batch_id)
        
        if batch.quantity>=qty_sold:
            batch.quantity = batch.quantity-qty_sold
            batch.save()
            Sale.objects.create(batch=batch,quantity_sold=qty_sold)
            
        return redirect('near_expiry')

    batches = ProductBatch.objects.order_by('expiry_date')
    return render(request, 'sell_product.html', {'batches':batches})

#Nearby expiry products
@login_required
def near_expiry(request):
    today = timezone.now().date()
    ProductBatch.objects.filter(expiry_date__lt=timezone.now().date()).delete()
    ProductBatch.objects.filter(quantity=0).delete()
    
    near_expiry_batches = ProductBatch.objects.filter(
        expiry_date__lte=today + timezone.timedelta(days=15)   #lte=> less than or equal to which is django orm condition checking
    ).order_by('expiry_date') 
    
    for i in near_expiry_batches:
        i.expiring_days = (i.expiry_date - timezone.now().date()).days       
            
    context = {
        'near_expiry_batches' : near_expiry_batches        
    }
    
    return render(request, 'near_expiry.html', context)

#Search the products & apply filters by quanity
@login_required
def search_products(request):
    query = request.GET.get('q','')
    min_quantity = request.GET.get('quantity','')
    
    results = ProductBatch.objects.all()
    if query:
        results = results.filter(
            Q(product__name__icontains=query) | Q(product__price__icontains=query)    #Here, Q is django object that wraps the filters so that I can do OR operation on queries.
        )
        
    if min_quantity.isdigit():
        results = results.filter(quantity__gte=int(min(min_quantity)))
        
    return render(request, 'search_products.html',{
        'results': results,
        'query': query,
        'min_quantity': min_quantity
    })