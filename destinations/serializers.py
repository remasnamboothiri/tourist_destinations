from rest_framework import serializers
from .models import Destination, DestinationImage

class DestinationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DestinationImage
        fields = ['id', 'image', 'caption', 'uploaded_at']

class DestinationSerializer(serializers.ModelSerializer):
    images = DestinationImageSerializer(many=True, read_only=True)
    uploaded_images = serializers.ListField(
        child=serializers.ImageField(max_length=1000000, allow_empty_file=False, use_url=False),
        write_only=True,
        required=False
    )
    
    class Meta:
        model = Destination
        fields = [
            'id', 'place_name', 'weather', 'state', 'district',
            'google_map_link', 'description', 'created_at', 
            'updated_at', 'images', 'uploaded_images'
        ]
    
    def create(self, validated_data):
        uploaded_images = validated_data.pop('uploaded_images', [])
        destination = Destination.objects.create(**validated_data)
        
        for image in uploaded_images:
            DestinationImage.objects.create(destination=destination, image=image)
        
        return destination
    
    def update(self, instance, validated_data):
        uploaded_images = validated_data.pop('uploaded_images', [])
        
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        for image in uploaded_images:
            DestinationImage.objects.create(destination=instance, image=image)
        
        return instance

class DestinationListSerializer(serializers.ModelSerializer):
    images_count = serializers.SerializerMethodField()
    first_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Destination
        fields = [
            'id', 'place_name', 'weather', 'state', 'district',
            'description', 'created_at', 'images_count', 'first_image'
        ]
    
    def get_images_count(self, obj):
        return obj.images.count()
    
    def get_first_image(self, obj):
        first_image = obj.images.first()
        if first_image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(first_image.image.url)
        return None