from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def analyze(request):
    # 1. HTML Form se data fetched kiya (Default ko empty string "" rakha hai)
    djtext = request.POST.get('text', '').strip()
    input_firstname = request.POST.get('firstname', '').strip()
    input_lastname = request.POST.get('lastname', '').strip()

    # Checkbox ki values li hain
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    newlineremover = request.POST.get('newlineremover', 'off')

    # Punctuations ki list
    punctuations = """!()-[]{};:'\,<>."/?@#$%^&*_~"""

    # First Name se punctuation hatane ka loop
    firstname_clean = ""
    for char in input_firstname:
        if char not in punctuations:
            firstname_clean += char

    # Last Name se punctuation hatane ka loop
    lastname_clean = ""
    for char in input_lastname:
        if char not in punctuations:
            lastname_clean += char

    # Agar main text khali hai
    if not djtext:
        params = {
            'purpose': 'Error',
            'analyzed_text': 'Error: Please write some text.',
            'first_name': "First Name: " + firstname_clean,
            'last_name': "Last Name: " + lastname_clean,
        }
        return render(request, 'analyze1.html', params)

    # 2. Main Logic (Text analysis)
    # Isko sequential banaya hai taaki agar MULTIPLE checkboxes on hon, toh saare apply hon
    analyzeds = djtext
    purpose_list = []

    if removepunc == "on":
        temp_text = ""
        for char in analyzeds:
            if char not in punctuations:
                temp_text += char
        analyzeds = temp_text
        purpose_list.append('Removed Punctuations')
        
    if fullcaps == "on":
        analyzeds = analyzeds.upper()
        purpose_list.append('Changed to Uppercase')
        
    if newlineremover == "on":
        temp_text = ""
        for char in analyzeds:
            if char != "\n" and char != "\r":
                temp_text += char
        analyzeds = temp_text
        purpose_list.append('Removed New Lines')

    # Agar koi bhi checkbox select nahi kiya gaya
    if removepunc != "on" and fullcaps != "on" and newlineremover != "on":
        purpose = "No Operation Selected"
        analyzeds = djtext
    else:
        purpose = ", ".join(purpose_list)

    # 3. Final Parameters jo HTML me pass honge
    if firstname_clean != '' and lastname_clean != '':
        params = {
            'purpose': purpose,
            'analyzed_text': analyzeds,
            'first_name': "Name   : " + firstname_clean[0].upper() + firstname_clean[1],
            'last_name':  lastname_clean,
        }
    else:
        params = {
            'purpose': purpose,
            'analyzed_text': analyzeds,
            'first_name': firstname_clean,
            'last_name': lastname_clean,
        }

    return render(request, 'analyze1.html', params)