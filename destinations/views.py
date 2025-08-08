

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.core.paginator import Paginator
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Destination, DestinationImage
from .serializers import DestinationSerializer, DestinationListSerializer

# API Views
class DestinationListCreateAPIView(generics.ListCreateAPIView):
    queryset = Destination.objects.all()
    parser_classes = (MultiPartParser, FormParser)
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return DestinationListSerializer
        return DestinationSerializer

class DestinationRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    parser_classes = (MultiPartParser, FormParser)

@api_view(['DELETE'])
def delete_destination_image(request, image_id):
    try:
        image = DestinationImage.objects.get(id=image_id)
        image.delete()
        return Response({'message': 'Image deleted successfully'})
    except DestinationImage.DoesNotExist:
        return Response({'error': 'Image not found'}, status=404)

# Template Views
def destination_list(request):
    destinations = Destination.objects.all()
    search_query = request.GET.get('search', '')
    
    if search_query:
        destinations = destinations.filter(
            place_name__icontains=search_query
        ) | destinations.filter(
            state__icontains=search_query
        ) | destinations.filter(
            district__icontains=search_query
        )
    
    paginator = Paginator(destinations, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'total_destinations': destinations.count()
    }
    return render(request, 'destinations/list.html', context)

def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, 'destinations/detail.html', {'destination': destination})

def destination_create(request):
    if request.method == 'POST':
        # Handle form submission
        place_name = request.POST.get('place_name')
        weather = request.POST.get('weather')
        state = request.POST.get('state')
        district = request.POST.get('district')
        google_map_link = request.POST.get('google_map_link')
        description = request.POST.get('description')
        
        destination = Destination.objects.create(
            place_name=place_name,
            weather=weather,
            state=state,
            district=district,
            google_map_link=google_map_link,
            description=description
        )
        
        # Handle multiple image uploads
        images = request.FILES.getlist('images')
        for image in images:
            DestinationImage.objects.create(
                destination=destination,
                image=image
            )
        
        messages.success(request, f'Destination "{place_name}" created successfully!')
        return redirect('destination_detail', pk=destination.pk)
    
    weather_choices = Destination.WEATHER_CHOICES
    return render(request, 'destinations/create.html', {'weather_choices': weather_choices})

def destination_update(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    
    if request.method == 'POST':
        destination.place_name = request.POST.get('place_name')
        destination.weather = request.POST.get('weather')
        destination.state = request.POST.get('state')
        destination.district = request.POST.get('district')
        destination.google_map_link = request.POST.get('google_map_link')
        destination.description = request.POST.get('description')
        destination.save()
        
        # Handle new image uploads
        images = request.FILES.getlist('images')
        for image in images:
            DestinationImage.objects.create(
                destination=destination,
                image=image
            )
        
        messages.success(request, f'Destination "{destination.place_name}" updated successfully!')
        return redirect('destination_detail', pk=destination.pk)
    
    weather_choices = Destination.WEATHER_CHOICES
    return render(request, 'destinations/update.html', {
        'destination': destination,
        'weather_choices': weather_choices
    })

def destination_delete(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    
    if request.method == 'POST':
        destination_name = destination.place_name
        destination.delete()
        messages.success(request, f'Destination "{destination_name}" deleted successfully!')
        return redirect('destination_list')
    
    return render(request, 'destinations/detail.html', {'destination': destination})
