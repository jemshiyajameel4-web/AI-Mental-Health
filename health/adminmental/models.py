from django.db import models

class TblArticles(models.Model):
    article_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_articles'
        verbose_name = 'Article'
        verbose_name_plural = 'Articles'

    def __str__(self):
        return self.title


class TblVideos(models.Model):
    video_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    # FileField saves the actual file to 'media/videos/' folder
    video_file = models.FileField(upload_to='videos/') 
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_videos'
        verbose_name = 'Video'
        verbose_name_plural = 'Videos'

    def __str__(self):
        return self.title
    

class TblQuestions(models.Model):
    question_id = models.AutoField(primary_key=True)
    question = models.TextField()
    
    # --- Existing Options ---
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)

    # --- NEW: Score Fields for each option ---
    option_a_score = models.IntegerField(default=0)
    option_b_score = models.IntegerField(default=0)
    option_c_score = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_questions'
        verbose_name = 'Question'
        verbose_name_plural = 'Questions'

    def __str__(self):
        return self.question[:50] + '...' if len(self.question) > 50 else self.question