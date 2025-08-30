from django.db.models.signals import post_save
from django.conf import settings
from django.db import models
from django.shortcuts import reverse

REGION_CHOICES = (
    ("N", "North Georgia"),
    ("S", "South Georgia"),
    ("E", "East Georgia"),
    ("W", "West Georgia"),
    ("A", "Metro Atlanta"),
)

CATEGORY_CHOICES = (
    ("A", "Attraction"),
    ("F", "Food"),
    ("S", "Shopping"),
    ("T", "Things to do"),
    ("O", "Others"),
)

TYPE_CHOICES = (
    ("MU", "Museums"),
    ("SS", "Scenic Spots"),
    ("HS", "Historic Sites"),
    ("ST", "Senior Travel"),
    ("GL", "Golfing"),
    ("ML", "Mall"),
    ("OL", "Outlet"),
    ("LO", "Local"),
    ("ME", "Mexico"),
    ("ER", "Europe"),
    ("AA", "Asia"),
)

LABEL_CHOICES = (("P", "primary"), ("S", "secondary"), ("D", "danger"))


class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    stripe_customer_id = models.CharField(max_length=50, blank=True, null=True)
    one_click_purchasing = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class Item(models.Model):
    title = models.CharField(max_length=100)
    rating = models.FloatField()
    likes = models.PositiveSmallIntegerField(default=0)
    views = models.PositiveSmallIntegerField(default=0)
    region = models.CharField(choices=REGION_CHOICES,
                              max_length=2, blank=True, null=True)
    category = models.CharField(choices=CATEGORY_CHOICES, max_length=2, )
    type = models.CharField(choices=TYPE_CHOICES,
                            max_length=2, blank=True, null=True)
    label = models.CharField(choices=LABEL_CHOICES, max_length=1)
    slug = models.SlugField()
    description = models.TextField()
    image = models.ImageField()
    address = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    zip = models.CharField(max_length=5, blank=True, null=True)
    link = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("core:place", kwargs={"slug": self.slug})

    def get_category_display(self):
        return self.category

    def get_add_to_want_to_go_url(self):
        return reverse("core:add-to-want-to-go", kwargs={"slug": self.slug})

    def get_remove_from_want_to_go_url(self):
        return reverse("core:remove-from-want-to-go", kwargs={"slug": self.slug})


class WantToGoItem(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)

    def __str__(self):
        return self.item.title


class WantToGo(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE)
    ref_code = models.CharField(max_length=20, blank=True, null=True)
    items = models.ManyToManyField(WantToGoItem)
    start_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username


class Press(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(blank=True, null=True)

    def __str__(self):
        return self.title


def userprofile_receiver(sender, instance, created, *args, **kwargs):
    if created:
        userprofile = UserProfile.objects.create(user=instance)


post_save.connect(userprofile_receiver, sender=settings.AUTH_USER_MODEL)
