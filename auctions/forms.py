from django import forms
from .models import Listing
from .models import Comment

class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ["title", "description", "bid_base"]


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ["title", "description", "bid_base", "category"]