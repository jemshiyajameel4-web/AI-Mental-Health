from django.db import models



class TblLogin(models.Model):
    email = models.EmailField(max_length=100, unique=True)
    password = models.CharField(max_length=128)
    role = models.CharField(
        max_length=50,
        choices=[
            ('admin', 'Admin'),
            ('doctor', 'Doctor'),
            ('user', 'User')
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email


class TblDoctor(models.Model):
    login = models.ForeignKey(
        TblLogin,
        on_delete=models.CASCADE
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    contact_no = models.CharField(max_length=15)
    specialization = models.CharField(max_length=100)
    experience = models.IntegerField()
    status = models.CharField(
        max_length=20,
        choices=[
            ('active', 'Active'),
            ('inactive', 'Inactive')
        ],
        default='active'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}"


class TblPatient(models.Model):
    login = models.ForeignKey(
        TblLogin,
        on_delete=models.CASCADE
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    contact_no = models.CharField(max_length=15)
    emergency_contact = models.CharField(max_length=15)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    

class TblFeedback(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    content = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.subject}"
    

class TblDoctorReview(models.Model):
    review_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(TblDoctor, on_delete=models.CASCADE)
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_doctor_review'

    def __str__(self):
        return f"{self.patient} → {self.doctor}"



class TblProfile(models.Model):
    profile_id = models.AutoField(primary_key=True)
    doctor = models.OneToOneField(
        TblDoctor, 
        on_delete=models.CASCADE, 
        related_name='profile'
    )
    photo = models.ImageField(
        upload_to='doctor_photos/', 
        blank=True, 
        null=True
    )
    description = models.TextField(
        blank=True, 
        null=True
    )
    social_media_links = models.TextField(
        help_text="Enter each link on a new line.",
        blank=True, 
        null=True
    )

    def __str__(self):
        return f"Profile for Dr. {self.doctor.first_name} {self.doctor.last_name}"




class TblPatientDoctor(models.Model):
    patient_doctor_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(TblDoctor, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_patient_doctor'
        unique_together = ('patient', 'doctor') # A patient can only have one mapping to a specific doctor

    def __str__(self):
        return f"{self.patient} - {self.doctor}"


class TblChat(models.Model):
    chat_id = models.AutoField(primary_key=True)
    doctor = models.ForeignKey(TblDoctor, on_delete=models.CASCADE, related_name='chats')
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE, related_name='chats')
    SENDER_CHOICES = [
        ('Doctor', 'Doctor'),
        ('Patient', 'Patient'),
    ]
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    message = models.TextField()
    time_stamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_chat'
        ordering = ['time_stamp']

    def __str__(self):
        return f"Message from {self.sender} at {self.time_stamp.strftime('%Y-%m-%d %H:%M')}"


class TblResponse(models.Model):
    response_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE)
    question = models.ForeignKey('adminmental.TblQuestions', on_delete=models.CASCADE) 
    option = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_response'

class TblAssessmentResult(models.Model):
    result_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE)
    total_score = models.IntegerField()
    max_score = models.IntegerField()
    performance_percentage = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_assessment_result'
        ordering = ['-created_at']
        verbose_name = 'Assessment Result'
        verbose_name_plural = 'Assessment Results'

    def __str__(self):
        return f"{self.patient} - {self.performance_percentage:.1f}% on {self.created_at.date()}"


class TblEmotionAnalysis(models.Model):
    emotion_id = models.AutoField(primary_key=True)
    patient = models.ForeignKey(TblPatient, on_delete=models.CASCADE)
    assessment_result = models.OneToOneField(
        TblAssessmentResult,
        on_delete=models.CASCADE,
        related_name='emotion_analysis',
        null=True,
        blank=True,
    )
    total_score = models.FloatField()
    positive_count = models.IntegerField(default=0)
    negative_count = models.IntegerField(default=0)
    sentence_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'tbl_emotion_analysis'
        ordering = ['-created_at']
        verbose_name = 'Emotion Analysis'
        verbose_name_plural = 'Emotion Analysis'

    def __str__(self):
        return f"{self.patient} - {self.total_score:.2f} ({self.created_at.date()})"


class TblPatientHistory(models.Model):
    history_id = models.AutoField(primary_key=True)
    patient_doctor = models.ForeignKey(TblPatientDoctor, on_delete=models.CASCADE)
    date = models.DateTimeField()
    notes = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'tbl_patient_history'
