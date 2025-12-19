from django.shortcuts import render
def index(request):
    parmas={'name':"Chirag","age":85}
    return render(request,'index.html',parmas)

def analyze(request):
    text1=request.GET.get('text1')
    upper=request.GET.get('upper','off')
    lower=request.GET.get('lower','off')

    if upper == 'on':
        parmas={'text1':text1.upper()}
    
    elif lower == 'on':
        parmas={'text1':text1.lower()}
        
    else:
        parmas={'text1':text1}
   
    return render(request,'analyze.html',parmas)