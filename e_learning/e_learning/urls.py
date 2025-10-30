"""
URL configuration for e_learning project.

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
from instructor import views
from student import views as studView
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls,name="admin"),
    path('instructor/reg',views.InstructorRegView.as_view(),name="insreg"),
    path('',studView.StudentView.as_view(),name="shome"),
    path('corse/detail/<int:id>',studView.CourseDetailView.as_view(),name="c_detail"),
    path('student/register',studView.StudentRegister.as_view(),name="sreg"),
    path('slogin',studView.StudentLogin.as_view(),name="slogin"),
    path("addcart/<int:id>",studView.AddToCartView.as_view(),name="addcart"),
    path("logout",studView.LogoutView.as_view(),name="logout"),
    path("cart_summary",studView.CartSummaryView.as_view(),name="cart_summary"),
    path("cart/delete/<int:id>",studView.DeleteFromCartView.as_view(),name="delete_cart"),
    path("student/payment/",studView.PaymentView.as_view(),name="payment"),
    path("payment/success/",studView.PaymentSuccessView.as_view(),name="paysuccess")

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
