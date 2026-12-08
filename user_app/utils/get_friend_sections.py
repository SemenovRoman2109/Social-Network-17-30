from ..models import Friendship, User

# Щоб отримати об'єкти з моделі відфільтровані за полем з іншої моделі
# Модель1.objects.filter(зв'язок__поле2="значення") - (поле2 - поле моделі2)

# Наприклад:
# Користувач.objects.filter(зв'язок-групи__назва="тест") - назва - поле з моделі Група

def get_friend_requests(user):
    requests = User.objects.filter(
        sent_friendships__to_user=user, 
        sent_friendships__status="pending"
    )
    return requests

def get_friends(user):
    sent_friends_ids = user.sent_friendships.filter(status='accepted').values_list("to_user_id", flat=True)
    received_friends_ids = user.received_friendships.filter(status='accepted').values_list("from_user_id", flat=True)
    
    friends_ids = list(sent_friends_ids) + list(received_friends_ids)
    friends = User.objects.filter(id__in=friends_ids)
    return friends

def get_friend_recommendations(user):
    sent_busy_ids = user.sent_friendships.values_list("to_user_id", flat = True)
    received_busy_ids = user.received_friendships.values_list("from_user_id", flat = True)

    busy_ids = list(sent_busy_ids) + list(received_busy_ids) + [user.id]
    recommendations = User.objects.exclude(id__in= busy_ids)
    return recommendations


# Модель.objects.filter(фільтрація).values_list("поле", flat=True)
# values_list - з всіх об'єктів моделі отримує тільки вказане поле (flat=True робить одним цільним списком)

# Модель.objects.exclude(поле=значення) - отримує всі об'єкти моделі окрім тих що підходять за перевіркою