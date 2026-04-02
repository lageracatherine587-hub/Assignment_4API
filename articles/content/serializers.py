from rest_framework import serializers
from .models import Article
from rest_framework import serializers
from .models import Article, JobPosting

class ArticleSerializer(serializers.ModelSerializer):
    content = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = ['id', 'title', 'content', 'is_premium', 'source', 'created_at']
        # fileds = '__all__'

    def get_content(self, obj):
        request = self.context.get('request')
        
        # If public, show content
        if not obj.is_premium:
            return obj.content
            
        # If premium, check authentication and subscription
        if request and request.user.is_authenticated:
            # Safely check if profile exists and has subscription
            if hasattr(request.user, 'userprofile') and request.user.userprofile.has_active_subscription:
                return obj.content
                
        # Fallback for unauthorized/unsubscribed users
        return "🔒 This is premium content. Please subscribe to read the full article."
    
class JobPostingSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPosting
        fields = '__all__'

    def to_representation(self, instance):
        """This is the 'Twist' for Field-Level Masking"""
        data = super().to_representation(instance)
        request = self.context.get('request')
        
        # Check if user is logged in AND has an active subscription
        user = request.user if request else None
        is_premium = (
            user and 
            user.is_authenticated and 
            hasattr(user, 'userprofile') and 
            user.userprofile.has_active_subscription
        )

        # If they are NOT premium, mask the specific fields
        if not is_premium:
            mask_text = "🔒 Premium Feature"
            data['company_name'] = mask_text
            data['salary_range'] = mask_text
            data['application_link'] = mask_text

        return data