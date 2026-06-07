import random
import string
from django.shortcuts import render

def home(request):
    password = ""
    message = ""

    if request.method == "POST":

        # Generate Password
        if "generate" in request.POST:
            length = int(request.POST.get("length", 16))
            characters = string.ascii_letters + string.digits + string.punctuation
            password = "".join(random.choice(characters) for i in range(length))

        # Validate Password
        if "validate" in request.POST:
            password = request.POST.get("password")

            if len(password) < 8:
                message = "Weak ❌ (Minimum 8 characters)"
            elif password.isalpha() or password.isdigit():
                message = "Medium ⚠️ (Use letters + numbers + symbols)"
            else:
                message = "Strong ✅"

    return render(request, "index.html", {"password": password, "message": message})