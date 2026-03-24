from django.urls import path
from myapp import views


urlpatterns=[
    path('',views.home,name='my_home'),
    path('about/',views.about,name='my_aboutus'),
    path('services/',views.services,name='my_services'),
    path('contact/',views.contact,name='my_contact'),
    path('gallery/',views.gallery,name='my_gallery')

]
# urlpatterns=[
#     path('',views.services,name='my_services')

# ]

