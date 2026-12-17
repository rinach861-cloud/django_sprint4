from uuid import uuid4
from django import forms
from django.utils import timezone

from blog.models import Comment, Post


class PostForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(PostForm, self).__init__(*args, **kwargs)
        if not self.instance.pk:
            self.fields['pub_date'].initial = timezone.now()

    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image and hasattr(image, 'image'):
            ext = {'JPEG': 'jpg', 'PNG': 'png', 'WEBP': 'webp'}.get(image.image.format)
            if not ext or image.size > 10485760:
                raise forms.ValidationError('Выберите PNG, JPEG или WebP до 10 МБ.')
            image.name = f'{uuid4().hex}.{ext}'
        return image

    class Meta:
        model = Post
        exclude = ('author', 'slug')
        widgets = {
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M', attrs={'type': 'datetime-local'}
            ),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        exclude = ('author', 'post', 'is_published')
