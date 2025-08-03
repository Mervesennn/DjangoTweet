from django.shortcuts import render,redirect
from . import models 
from django.urls  import reverse,reverse_lazy
from tweetapp.forms import AddTweetForm,AddTweetModelForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView
from django.http import HttpResponseRedirect



# Create your views here.

def listtweet(request):
    all_tweets=models.Tweet.objects.all()
    tweet_dict={"tweets":all_tweets}
    return render(request,'tweetapp/listtweet.html',context=tweet_dict)


@login_required(login_url="/login")
def addtweet(request):
    if request.POST:
        message = request.POST["message"]
        '''
        tweet = models.Tweet(nickname,message)
        tweet.save()
        '''
        models.Tweet.objects.create(username=request.user,message=message)
        return redirect(reverse('tweetapp:listtweet'))
    else:
        return render(request,'tweetapp/addtweet.html')
    
def addtweetbyform(request):
    if request.method == "POST":
        form=AddTweetForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            return redirect(reverse('tweetapp:listtweet'))
        else:
            print("error in form!")
            return render(request,'tweetapp/addtweetbyform.html',context={"form":form})


    else:
        form = AddTweetForm()
        return render(request,'tweetapp/addtweetbyform.html',context={"form":form})
    
def addtweetbymodelform(request):
    if request.method == "POST":
        form=AddTweetModelForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            return redirect(reverse('tweetapp:listtweet'))
        else:
            print("error in form!")
            return render(request,'tweetapp/addtweetbymodelform.html',context={"form":form})


    else:
        form = AddTweetModelForm()
        return render(request,'tweetapp/addtweetbymodelform.html',context={"form":form})
    
@login_required
def deletetweet(request,id):
    tweet= models.Tweet.objects.get(pk=id)
    if request.user == tweet.username:
        models.Tweet.objects.filter(id=id).delete()
        return redirect('tweetapp:listtweet')

    
class SignUpViews(CreateView):
    form_class=UserCreationForm
    template_name="registration/signup.html"
    success_url=reverse_lazy("login")
    def form_valid(self, form):
        # signup başarılı, login sayfasına yönlendir
        self.object = form.save()
        return HttpResponseRedirect(self.get_success_url())
      
   