from django.http import JsonResponse

def poultry_list(request):
    data = [
        {
            "title": "Broiler Production",
            "description": "Learn meat production poultry farming."
        },
        {
            "title": "Layer Production",
            "description": "Learn egg production systems."
        }
    ]

    return JsonResponse(data, safe=False)