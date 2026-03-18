

from django.shortcuts import render

def map_view(request):
    return render(request, "map.html")

from django.http import JsonResponse
from .models import Canal

def canals_geojson(request):

    features = []

    canals = Canal.objects.all()

    for canal in canals:

        if canal.geojson:

            features.append({
                "type": "Feature",
                "geometry": canal.geojson,
                "properties": {
                    "name": canal.canal_name,
                    "code": canal.canal_code,
                    "district": canal.district,
                    "length": canal.length_km
                }
            })

    return JsonResponse({
        "type": "FeatureCollection",
        "features": features
    })
