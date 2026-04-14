from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render,redirect
from .forms import UserForms
from mrdev_service.models import mrdev_user
from django.core.mail import send_mail

def homePage(request):

    
    data={
        'title':'MrDev',
        'field':'Web Development',
        'text':'Welcome to MrDev',
        'developers':['Maaz','Yousuf','Abdullah'],
        'numbers':[14,24,56,32,76,85,32],
        'number':[],
        'projects':[
            {'name':'maaz','project':'movie_booking_system'},
            {'name':'yousuf','project':'doctor_appointment_system'},
            {'name':'abdullah','project':'lawyer_booking_system'}
        ]
    }
    return render(request,"home.html",data)

def index(request):
    # send_mail(
    #     'welcome',
    #     'how r u?',
    #     'mrdev1245229@gmail.com',
    #     ['maazurrehman468@gmail.com'],
    #     fail_silently=False,
    # )
    return render(request,"index.html")

def aboutUs(request):
    if request.method=="GET":
        output=request.GET.get('output')
    return render(request,"about.html",{'show':output})

def contactUs(request):
    return render(request,"contact.html")

def djangoForms(request):
    fm=UserForms()
    data={'form':fm}
    return render(request,"djangoForm.html",data)

def services(request):
    tbl_data=mrdev_user.objects.all().order_by('-username')

    Data={'tbl_data':tbl_data}
    return render(request,"service.html",Data)

def submitForm(request):
    try:
        if request.method=="POST":
            # validation
            if request.POST['name']=="" or request.POST['email']=="" or request.POST['password']=="":
                return render(request,"form.html",{'error':True})
                
            name=request.POST['name']
            email=request.POST['email']
            password=request.POST['password']
            insert_data=mrdev_user(username=name,email=email,password=password)
            insert_data.save()
            x='data inserted'
            
            return render(request,"form.html",{'x':x}) 
    except:
        pass
    return render(request,"form.html")
    
    

def userForm(request):
    try:
        if request.method=="POST":
            name1=request.POST['name']
            email=request.POST['email']
            password=request.POST['password']
            num=request.POST['num']
            formData=[name1,email,password,num]
            temp=num
            
            url="/form/?output{}".format(temp)
            
            return redirect(url)
        
    except:
        pass
    return render(request,"form.html")


def course(request):
    return HttpResponse('Welcome to courses')

# def courseDetails(request,course_id):
#     return HttpResponse(course_id)

# def courseDetails2(request,course_name):
#     return HttpResponse(course_name)

# def courseDetails3(request,course_desc):
#     return HttpResponse(course_desc)

def courseDetails4(request,course_all_data):
    return HttpResponse(course_all_data)


def search(request):
    # __icontains used to search data from incomplete word like M or Ma for Max
    tbl_data=mrdev_user.objects.all()
    if request.method=="POST":
        sd=request.POST['searched_name']
        if sd!=None:
            tbl_data=mrdev_user.objects.filter(username__icontains=sd)
    Data={'tbl_data':tbl_data}
    return render(request,"search.html",Data)
