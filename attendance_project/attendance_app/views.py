from django.shortcuts import render

def index(request):
    percentage=None
    if request.method=='POST':
        attended=int(request.POST.get('attended'))
        total=int(request.POST.get('total'))
        if total>0:
            percentage=round((attended/total)*100,2)
    return render(request,'index.html',{'percentage':percentage})
