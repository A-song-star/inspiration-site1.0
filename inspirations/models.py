
# Create your models here.
from django.db import models
from django.utils import timezone

class Inspiration(models.Model):
    title = models.CharField('标题', max_length=200)
    source = models.CharField('来源', max_length=100, blank=True)
    pain_point = models.TextField('痛点')
    solution = models.TextField('实现思路')
    reference = models.TextField('参考案例', blank=True)
    created_at = models.DateTimeField('创建时间', default=timezone.now)
    updated_at = models.DateTimeField('更新时间', auto_now=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = '灵感'
        verbose_name_plural = '灵感'
        ordering = ['-created_at']   # 默认按创建时间倒序