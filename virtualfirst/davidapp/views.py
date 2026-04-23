from django.shortcuts import render
import datetime

# Create your views here.
def indexPage(request):
    # Logic to handle the request can be added here
    return render(request, "index.html")

def aboutPage(request):
    #Logic to handle request can be added here
    return render(request, "about.html")

def homePage(request):
    #Greeting text
    now = datetime.datetime.now()
    greeting = ""
    if now.hour < 12:
        greeting = "Good Morning"
    elif now.hour < 18:
        greeting = "Good Afternoon"
    else:
        greeting = "Good Evening"

    
    context = {
        "name": "Belinda",
        "date": datetime.datetime.now(),
        "budget": 1000000,
        "greeting": greeting,
    }
    return render(request, "home.html", context)

def addPage(request):
    return render(request, "add.html")
 
def loginPage(request):
    #request can be GET or POST
    if request.method == "POST":
       # print("Form submitted")
        payload = request.POST
        sent_item = payload.get("item_name")
        sent_unit_price = payload.get("unit_price")
        sent_quantity = payload.get("quantity")
        sent_description = payload.get("description")
        print("form submitted", payload)
    return render(request, "login.html")

def logoutPage(request):
    if request.method == "POST":
        form = request.POST
        #print(form)
        #retrieve the data from form
        email = form.get("email")
        password = form.get("password")
        print(email, password)

    return render(request, "logout.html")

def taxesPage(request):
    if request.method == "POST":
        # Do the logic under for when the user has submitted some sort of data
        # Get the body for the post
        payload = request.POST
        # Get the income from that body
        income = payload.get("income")
        # Convert the value to make sure  its an integer
        income = int(income)
        # Check if the income is less than 210000 
        # Declare the percentage for the payee and nssf
        paye = 38/100
        nssf = 10/100
        # Check the income against the tax brackets and calculate the taxes
        if income < 210000:
            total_paye = 0
            total_nssf = 0
            total_deductions = 0
            net_income = income
        else:
            # calculate the payee and nssf
            # calculate the total deductions
            # calculate the net income
            total_paye = income * paye
            total_nssf = income * nssf
            total_deductions = income * total_deductions
            net_income = income - total_deductions
            

        context = {
            "income": income,
            "total_paye": total_paye,
            "total_nssf": total_nssf,
            "total_deductions": total_deductions,
            "net_income": net_income,
            }
        return render(request, "taxes.html", context)
    return render(request, "taxes.html")