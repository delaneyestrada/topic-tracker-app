from django.db import models
from django.utils.translation import gettext_lazy as _

class Topic(models.Model):
    
    # class EnabledSources(models.TextChoices):
    #     WIKIPEDIA = 'Wikipedia', _('Wikipedia')
    #     ARTICLES = 'Articles', _('Articles')

    # def get_enabled_sources(self) -> EnabledSources:
    #     return self.EnabledSources(self.enabled_sources)
    
    topic_name = models.CharField(max_length=200)
    enabled_sources = models.CharField(
        max_length=200,
        # choices=EnabledSources.choices,
        # default=EnabledSources.WIKIPEDIA
    )
    
    def __str__(self):
        return self.topic_name
    
class Source(models.Model):
    source_name = models.CharField(max_length=200)

    def __str__(self):
        return self.source_name
    
class TopicEntry(models.Model):
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    source = models.ForeignKey(Source, on_delete=models.CASCADE)
    info = models.CharField(max_length=9999)
    created_date = models.DateTimeField("date created")
    updated_date = models.DateTimeField("date last updated")

    def __str__(self):
        return self.topic.topic_name + ": " + self.source.source_name

