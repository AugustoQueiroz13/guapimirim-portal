class CacheApiMiddleware:
    """Cache curto nas respostas GET da API publica para abrir mais rapido."""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if request.method == 'GET' and request.path.startswith('/api/') and response.status_code == 200:
            response['Cache-Control'] = 'public, max-age=300, stale-while-revalidate=600'
        return response
