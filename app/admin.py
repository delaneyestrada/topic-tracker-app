from django.contrib import admin

from .models import Topic, Source, TopicEntry

admin.site.register([Topic, Source, TopicEntry])
