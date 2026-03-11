import os

transactions = []
expense_total = 0
revenue_total = 0

def finance_values(type_name) :

    value = float(input('Please type the value: R$'))
    category = input(f'Type the category of the {type_name}: ')
    description = input(f'Please describe the {type_name} briefly: ')

    transaction = {
        'Type': f'{type_name}',
        'Value': f'R${value}',
        'Category': f'{category}',
        'Description': f'{description}',
    }

    transactions.append(transaction)
    print(f'Your {type_name} has been added to your financial report.', '\n')
    return value

def printing_categories(type_name) :
    for i in range(len(transactions)) :
        if transactions[i]['Type'] == f'{type_name}' :
            print(f'{transactions[i]['Category']}: {transactions[i]['Value']}')
    print()

def printing_balance(profit, loss) :
    print(f'Your account balance is: R${profit - loss}')
    print()

while True :
    print('1 - Add an expense', '\n' \
    '2 - Add a revenue', '\n' \
    '3 - See month report', '\n' \
    '4 - See categories' '\n' \
    '5 - Exit platform \n')
    option = input('Please select an option by typing its corresponding number: ').strip()
    print()
    
    try :
        option_int = int(float(option))

        if option_int > 5 or option_int < 1 :
            os.system('cls')
            print('Please type an integer number inside the range (1-5)', '\n')
            continue

    except ValueError :
        os.system('cls')
        print('Please type a number. ', '\n')
        continue

    match option_int :
        case 1 :
            expense_total += finance_values('expense')
            continue
        case 2 :
            revenue_total += finance_values('revenue')
            continue
        case 3 :
            print('---------MONTH REPORT----------', '\n')
            for i in range(len(transactions)) :
                print(f'{i+1} | {transactions[i]['Type']} | {transactions[i]['Value']} | {transactions[i]['Category']} | {transactions[i]['Description']} ')
            print()
            printing_balance(revenue_total, expense_total)
            continue
        case 4 :
            print('---------EXPENSES BY CATEGORY----------', '\n')
            printing_categories('expense')

            print('---------REVENUE BY CATEGORY----------', '\n')
            printing_categories('revenue')
        case 5 :
            print('You got out the platform, see you soon!')
            break
    continue