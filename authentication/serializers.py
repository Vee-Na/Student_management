from rest_framework import serializers
from . models import Profile

class ProfileSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model=Profile
        fields=['id','username','roll']