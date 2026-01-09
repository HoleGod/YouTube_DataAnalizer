from django.shortcuts import render
from .services import SearchService


def search_view(request):
	query = request.GET.get("q", "").strip()
	results = []

	if query:
		service = SearchService()
		results = service.get_search_info(query)

	return render(
		request,
		"analizer/search.html",
		{
			"results": results,
		}
	)
