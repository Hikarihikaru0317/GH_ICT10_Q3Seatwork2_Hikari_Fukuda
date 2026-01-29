# if-elif-else statement
from pyscript import display, document 


def students_classification(e):
    document.getElementById('result1').innerHTML = ''

    classification = float(document.getElementById('number1').value)

    if classification >= 7:
        display(f'Welcome to the Green Hornets!🟢', target='result')

    elif classification >=8:
        display(f'Welcome to the red buldogs!🔴', target='result')


    elif classification >= 9:
        display(f'Welcome to the Yellow Tigers🟡', target='result')


    elif classification >= 10:
        display(f'Welcome to the Blue Bears🔵', target='result')


  