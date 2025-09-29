"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('login/',views.login,name="login"),
    path('logout/',views.logout,name="logout"),
    path('signup/',views.signup,name="signup"),
    path('contact/',views.contact,name="contact"),
    path('',views.index,name="index"),
    path('about/',views.about,name="about"),
    path('iphone/',views.iphone,name="iphone"),
    path('watch/',views.watch,name="watch"),
    path('addcard/<int:id>/',views.addcard,name="addcard"),
    path('card/',views.card,name="card"),
    path('card_remove/<int:id>/',views.card_remove,name="card_remove"),
    path('checkout/',views.checkout,name="checkout"),
    path('product/<int:id>/',views.product,name="product"),

    path('addadmin/',views.addadmin,name="addadmin"),
    path('admin/', views.adminn,name="adminn"),
    path('adminlogin/',views.adminlogin,name="adminlogin"),
    path('adminlogout/',views.adminlogout,name="adminlogout"),
    path('order/', views.order,name="order"),
    path('ordaddres/<str:name>/', views.ordaddres,name="ordaddres"),
    path('addproduct/',views.addproduct,name="addproduct"),
    # path('admin/',views.admin,name="admin"),
    path('adminchange/',views.adminchange,name="adminchange"),
    path('adminupdate/<int:id>/',views.adminupdate,name="adminupdate"),
    path('dltadmin/<int:id>/',views.dltadmin,name="dltadmin"),
    path('contactinfo/',views.contactinfo,name="contactinfo"),
    path('dltconinfo/<int:id>',views.dltconinfo,name="dltconinfo"),
    path('updateproduct/<int:id>/',views.updateproduct,name="updateproduct"),
    path('dltproduct/<int:id>/',views.dltproduct,name="dltproduct"),
    path('productinfo/',views.productinfo,name="productinfo"),
    path('watchupadate/',views.watchupdate,name="watchupdate"),
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
