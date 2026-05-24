from django.shortcuts import render, get_object_or_404, redirect
from .models import HeroSection, StatItem, TrendingTopic, FeaturedCourse, Footer, TrendingCourse


def homepage(request):
    hero = HeroSection.objects.first()
    stats = StatItem.objects.all()
    topics = TrendingTopic.objects.all()
    courses = FeaturedCourse.objects.all()
    footer = Footer.objects.first()
    trendingcourse = TrendingCourse.objects.all()

    return render(request, "HomepageApp/homepage.html", {
        "hero": hero,
        "stats": stats,
        "topics": topics,
        "courses": courses,
        "footer": footer,
        "trendingcourse" : trendingcourse,
    })

def choose(request):

    return render(request,'HomepageApp/choose.html')

def product_popup(request, id):
    trendingcourse = get_object_or_404(TrendingCourse, id=id)

    # redirect if condition is met (example: always redirect if found)
    return render(request,'HomepageApp/trendingcourse.html', {"trendingcourse": trendingcourse})
