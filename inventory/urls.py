from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view,name = 'login'),
    path('add-product/',views.add_product,name='add_product'),
    path('sell-product/',views.sell_product,name='sell_product'),
    path('near-expiry/',views.near_expiry,name='near_expiry'),
    path('search-products/',views.search_products,name='search_products'),    
]
