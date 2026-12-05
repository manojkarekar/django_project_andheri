from django.views import View
from django.shortcuts import render

from .models import Student


class Home(View):

    def get(self,request):
        stu = Student.objects.all()
        print(stu)

        for s in stu:
            print(s.name)
        return render(request,'index.html',{'students':stu})


