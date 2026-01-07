from django.shortcuts import render, redirect
#from django.contrib.auth import authenticate, login
from django.views.generic import TemplateView
#from django.contrib.auth.models import User
#from django.core.files.storage import FileSystemStorage

#from .models import UserType, user_register, company_register


class IndexView(TemplateView):
    template_name = 'index.html'


class login_view(TemplateView):
    template_name = "login.html"

    # def post(self, request, *args, **kwargs):
    #     username = request.POST['username']
    #     password = request.POST['password']

    #     user = authenticate(username=username, password=password)

    #     if user:
    #         login(request, user)

    #         if user.is_superuser:
    #             return redirect('/admin/')

    #         user_type = UserType.objects.get(user=user).type

    #         if user_type == "user":
    #             return redirect('/user/')
    #         elif user_type == "company":
    #             return redirect('/company/')
    #         else:
    #             return render(request, 'login.html', {
    #                 'message': 'Unauthorized account type'
    #             })
    #     else:
    #         return render(request, 'login.html', {
    #             'message': 'Invalid username or password'
    #         })


class user_registration(TemplateView):
    template_name = 'user_register.html'

#     def post(self, request, *args, **kwargs):
#         try:
#             user = User.objects.create_user(
#                 username=request.POST['email'],
#                 email=request.POST['email'],
#                 password=request.POST['password'],
#                 first_name=request.POST['name'],
#                 last_name='0'
#             )

#             image = request.FILES['iimage']
#             fs = FileSystemStorage()
#             filename = fs.save(image.name, image)

#             reg = user_register(
#                 user=user,
#                 mobile=request.POST['phone'],
#                 state=request.POST['state'],
#                 district=request.POST['district'],
#                 gender=request.POST['gender'],
#                 address=request.POST['address'],
#                 pincode=request.POST['pincode'],
#                 user_image=filename
#             )
#             reg.save()

#             UserType.objects.create(user=user, type='user')

#             return render(request, 'index.html', {
#                 'message': 'Registered successfully. Wait for admin approval.'
#             })

#         except:
#             return render(request, 'index.html', {
#                 'message': 'User already exists'
#             })


class company_registration(TemplateView):
    template_name = "company_register.html"

#     def post(self, request, *args, **kwargs):
#         try:
#             user = User.objects.create_user(
#                 username=request.POST['email'],
#                 email=request.POST['email'],
#                 password=request.POST['password'],
#                 first_name=request.POST['name'],
#                 last_name='0'
#             )

#             image = request.FILES['iimage']
#             fs = FileSystemStorage()
#             filename = fs.save(image.name, image)

#             reg = company_register(
#                 user=user,
#                 mobile=request.POST['phone'],
#                 state=request.POST['state'],
#                 district=request.POST['district'],
#                 address=request.POST['address'],
#                 pincode=request.POST['pincode'],
#                 company_image=filename
#             )
#             reg.save()

#             UserType.objects.create(user=user, type='company')

#             return render(request, 'index.html', {
#                 'message': 'Company registered successfully.'
#             })

#         except:
#             return render(request, 'index.html', {
#                 'message': 'Company already exists'
#             })
