# mens_wearapp/urls.py

from django.urls import path
from . import views

app_name = 'mens_wearapp'  # Namespace for the app

urlpatterns = [
    path('', views.home, name='home'),
    path('shop/', views.Accessories, name='shop'),
    path('new/', views.new, name='new'),
    path('go/', views.go, name='go'),
    path('professional/', views.professional, name='professional'),
    path('casual/', views.casual, name='casual'),
    path('footwear/', views.footwear, name='footwear'),
    path('accessories/', views.Accessories, name='accessories'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('buying1/', views.buying1, name='buying1'),
    path('newarrivals/', views.new_arrivals, name='new_arrivals'),
    path('newarrivals/', views.newarrivals, name='newarrivals'),
    path('new_arrivals/', views.new_arrivals, name='new_arrivals'),
    path('contact/', views.contact, name='contact'),
    path('shipping/', views.shipping, name='shipping'),
    path('return_policy/', views.return_policy, name='return_policy'),
    path('about/', views.about, name='about'),
    path('collection/', views.collection, name='collection'),
    path('shop/', views.collection, name='shop'),   





    

]

