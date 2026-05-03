from django.contrib.auth.models import User
from users.models import UserProfile
import random

def assign_courier():
    courier_list = UserProfile.objects.filter(is_courier=True)
    courier_list = list(courier_list)
    if not courier_list:
        return None
    else:
        courier_profile = random.choice(courier_list)
        return courier_profile.user                        