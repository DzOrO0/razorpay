from django.shortcuts import render,redirect
from django.views import View
from instructor.models import Courses,User,Kart,Order
from instructor.forms import InstructorCreateForm
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from student.authentication import login_recquired
import razorpay
from django.db.models import Sum
from django.views.decorators.csrf import csrf_exempt


RZP_KEY_ID="rzp_test_RZC1PeDNTs7gNS"
RZP_KEY_SECRET="i39tm15gZeGnAFP8KouTIU25"




class StudentRegister(View):
    def get(slef,request):
        form=InstructorCreateForm()
        return render(request,'student_register.html',{'form':form})
    # def post(self,request):
    #     fname = request.POST.get("firstname")
    #     email = request.POST.get("email")
    #     username = request.POST.get("username")
    #     psw = request.POST.get("password")
    #     try:
    #         User.objects.create_user(first_name=fname,username=username,email=email,password=psw)
    #         messages.success(request,"Successfull")
    #         return redirect("slogin")
    #     except:
    #         messages.warning(request,"registeration failed")
    #         return redirect("sreg")
    def post(self,request):
        form=InstructorCreateForm(request.POST)
        if form.is_valid():
            User.objects.create_user(**form.cleaned_data)
            messages.success(request,"Registered Successfully Login Now")
            return redirect("slogin")
        else:
            messages.warning(request,"registeration failed")
            return redirect("sreg")




class StudentLogin(View):
    def get(slef,request):
        form=InstructorCreateForm()
        return render(request,'student_register.html',{'form':form})
    def post(self,request):
        print(request.POST)
        username=request.POST.get("username")
        psw=request.POST.get("password")
        res=authenticate(request,username=username,password=psw)
        if res:
            login(request,res)
            if res.role == "student":
                return redirect("shome")
            else:
                return redirect("insreg")
        else:
            return HttpResponse("failed")
            
            
        

class StudentView(View):
    def get(self,request):
        courses=Courses.objects.all()
        user=request.user
        return render(request,'student_home.html',{"courses":courses,"user":user})


class CourseDetailView(View):
    def get(self,request,**kwargs):
        courses=Courses.objects.get(id=kwargs.get("id"))
        return render (request,'course_detail.html',{"cours":courses})
    

@method_decorator(login_recquired,name="dispatch")
class AddToCartView(View):
    def get(self,request,**kwargs):
        course_instance=Courses.objects.get(id=kwargs.get("id"))
        user_instance=request.user
        #now we need to add this course to cart table using the courseand user instances here we use et or create method fo models 
        #ie get or create checks whether this course exist in cart table if not creates a record
        res_instance,created=Kart.objects.get_or_create(course_instance=course_instance,user_instance=user_instance)
        print(res_instance,created)
        return redirect("shome")


class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("shome")

@method_decorator(login_recquired,name="dispatch")
class CartSummaryView(View):
    def get(slef,request):
        cart_list=Kart.objects.filter(user_instance=request.user)
        subtotal=0
        for item in cart_list:
            subtotal+=int(item.course_instance.price)

        tax = 0.1 * subtotal
        totl=subtotal+tax


        
        return render(request,"cart_summary.html",{'cart_list':cart_list,"subtotal":subtotal,"tax":tax,"totl":totl})
    

class DeleteFromCartView(View):
    def get(self,request,**kwargs):
        Kart.objects.get(id=kwargs.get("id")).delete()
        return redirect("cart_summary")
    

class PaymentView(View):
    def get(self,request,**kwargs):
        cart_list=request.user.user_cart.all()
        total_price=cart_list.aggregate(sum=Sum("course_instance__price")).get("sum") or 0
        t=float(total_price)
        print(t)
        order_instance=Order.objects.create(student=request.user,total=t)
        if cart_list:
            for cart in cart_list:
                order_instance.course_instances.add(cart.course_instance)

        

        client = razorpay.Client(auth=(RZP_KEY_ID, RZP_KEY_SECRET))
        DATA = {
            "amount": t*100,
            "currency": "INR",
            "receipt": "receipt#1",
            
        }
        pay_obj=client.order.create(data=DATA)
        id=pay_obj.get("id")
        order_instance.rzp_order_id=id
        order_instance.save()
        # print(order_instance)
        amount=t*100
        user=request.user
        
        
        # print(pay_obj)
        return render(request,"payment.html",{"id":id,"amount":amount,"key":RZP_KEY_ID,"user":user})
    
@method_decorator(csrf_exempt, name='dispatch')
class PaymentSuccessView(View):
    def post(self,request):
        data=request.POST
        # print("--------------------------------------------",data)
        # order_instance=Order.objects.get("")
        id1=data.get('razorpay_order_id') 
        id2=Order.objects.get(rzp_order_id=id1)
        
        if id2:
        
            return HttpResponse("success")
        
