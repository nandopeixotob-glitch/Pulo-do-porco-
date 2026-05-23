import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import Score


# Hora 2: view principal que renderiza a tela do jogo e mostra os top 5 recordes.
def index(request):
    top_scores = Score.objects.all()[:5]
    return render(request, 'game/index.html', {'top_scores': top_scores})


# Hora 2: endpoint AJAX que recebe a pontuação ao fim de cada partida e salva no banco.
@require_POST
def save_score(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
    except json.JSONDecodeError:
        return JsonResponse({'success': False, 'error': 'Payload inválido'}, status=400)

    score_value = payload.get('score')
    user_name = payload.get('user', '').strip() or 'Jogador'

    if score_value is None or not isinstance(score_value, int) or score_value < 0:
        return JsonResponse({'success': False, 'error': 'Pontuação inválida'}, status=400)

    Score.objects.create(user=user_name, score=score_value)
    return JsonResponse({'success': True, 'score': score_value})
