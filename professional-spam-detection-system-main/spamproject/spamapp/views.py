from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import ClassificationLog
from .serializers import ClassificationLogSerializer, SpamInputSerializer
from ml_engine.services import spam_service

def home(request):
    """
    Main dashboard view:
    - Handles single message classification.
    - Displays the history of recent classifications.
    """
    result = None
    message = ""
    confidence = 0
    
    if request.method == 'POST':
        message = request.POST.get('message', '')
        
        if message:
            # Use the professional service layer
            result, confidence = spam_service.predict(message)
            
            if result:
                # Log the classification to the database for history/analytics
                ClassificationLog.objects.create(
                    message=message,
                    prediction=result,
                    confidence=confidence
                )
            else:
                result = "Error: ML Model failed to load. Please check your model installation paths."
                confidence = 0
            
    # Fetch recent history (last 10 items)
    history = ClassificationLog.objects.all()[:10]
    
    return render(request, 'index.html', {
        'result': result, 
        'message': message, 
        'confidence': confidence,
        'history': history
    })

class SpamClassifierAPI(APIView):
    """
    Professional REST API for Spam Detection.
    - POST: Send a message to get classification & confidence.
    - GET: Get history of classifications.
    """
    def post(self, request):
        serializer = SpamInputSerializer(data=request.data)
        if serializer.is_valid():
            message = serializer.validated_data['message']
            prediction, confidence = spam_service.predict(message)
            
            # Log results
            log = ClassificationLog.objects.create(
                message=message,
                prediction=prediction,
                confidence=confidence
            )
            
            return Response({
                "status": "success",
                "prediction": prediction,
                "confidence": f"{confidence}%",
                "log_id": log.id
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        logs = ClassificationLog.objects.all()[:20]
        serializer = ClassificationLogSerializer(logs, many=True)
        return Response(serializer.data)
