from django.shortcuts import render
from .models import Tweet,Comment
from .forms import TweetForm
from django.shortcuts import get_object_or_404,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

# Create your views here.

@login_required
def tweetlist(request):
    tweets= Tweet.objects.all() .order_by('-Created_at')
    return render(request,"tweet/page.html",{"tweets": tweets})

@login_required
def tweet_create(request):
    if request.method == "POST":
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            tweet = form.save(commit=False)
            tweet.user = request.user
            tweet.save()
            form.save_m2m() 
            return redirect('tweet_list')
    else:
        form = TweetForm()
    return render(request, 'tweet/tweet_form.html', {'form': form})

@login_required
def tweet_edit(request,tweet_id):
    tweet=get_object_or_404(Tweet,pk=tweet_id,user=request.user)
    if(request.method=='POST'):
        form=TweetForm(request.POST,request.FILES,instance=tweet)
        if form.is_valid():
            tweet=form.save(commit=False)
            tweet.user=request.user
            tweet.save()
            return redirect("tweet_list")
    else:
        form=TweetForm(instance=tweet)
    return render(request, 'tweet/tweet_form.html', {'form': form})

@login_required
def tweet_del(request,tweet_id):
    tweet=get_object_or_404(Tweet,pk=tweet_id,user=request.user)
    if request.method=='POST':
        tweet.delete()
        return redirect("tweet_list")
    return render(request, 'tweet/tweet_del.html', {'tweet': tweet})
        

def tweet_search(request):
    query = request.GET.get('username')  
    tweets = []
    user_exists = False

    if query:
        try:
            user = User.objects.get(username=query)
            tweets = Tweet.objects.filter(user=user).order_by('-Created_at')
            user_exists = True
        except User.DoesNotExist:
            tweets = []
            user_exists = False

    return render(request, "tweet/tweet_search.html", {"tweets": tweets, "query": query, "user_exists": user_exists})

@login_required
def tweet_cmt(request, tweet_id):
    tweet = get_object_or_404(Tweet, pk=tweet_id)

    if request.method == 'POST':
        text = request.POST.get("text")
        if text and text.strip():
            Comment.objects.create(
                tweet=tweet,
                user=request.user,
                text=text
            )
        return redirect('tweet_cmt', tweet_id=tweet.id)

    comments = tweet.comments.all().order_by('-created_at')
    return render(request, 'tweet/tweet_cmt.html', {'tweet': tweet, 'comments': comments})