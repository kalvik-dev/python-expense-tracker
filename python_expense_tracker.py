import json
data=[]
def add_expense():
    expense={'id':0,'amount':0,'category':'','date':''}
    expense['amount']=int(input('Amount:'))
    expense['category']=input('Category:(Food, Travel, Bills, Shopping, Entertainment): ')
    expense['date']=input('Date (dd-mm-yyyy):')
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
    except:
        data=[]
    if(len(data)==0):
        next_id=1
        expense['id']=next_id
    else:
        expense['id']=data[-1]['id']+1
    data.append(expense)
    with open('expense.json','w') as file:
        json.dump(data,file,indent=4)
    print('Expense Tracked...')

def view_expense():
    view_category=input('Enter category to view (Food, Travel, Bills, Shopping, Entertainment):')
    total=0
    category_list=[]
    flag=0
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            flag=1
    except:
        data=[]
    
    if(flag==1):
        for expense in data:
            if(expense['category']==view_category):
                category_list.append(expense)
        print('Category:',view_category)
        print('\n----------Expenses----------\n')
        for i in category_list:
            print(i['amount'],' | ',i['category'],' | ',i['date'])
            total+=i['amount']
        print('Total:',total)
    else:
        print('No Data Available')

def view_all_expenses():
    data=[]
    flag=0
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            flag=1
    except:
        data=[]
    if flag==1:
        for each_expense in data:
            print(each_expense['id']," | ",each_expense['amount']," | ",each_expense['category']," | ",each_expense['date'])
    else:
        print('No Data Available\n')

def delete_expense():
    data=[]
    flag=0
    found=0
    delete_id=int(input('Enter ID to delete:'))
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            flag=1
    except:
        data=[]
    if(flag==1):
        for expense in data:
            if(expense['id']==delete_id):
                found=1
                data.remove(expense)
                print('Expense Deleted Successfully...')
                break
        with open('expense.json','w') as file:
            json.dump(data,file,indent=4)
    if(flag==0 or found==0):
        print('No Data Available\n')
    
def monthly_expense():
    view_month=input('Enter month & year to view (mm-yyyy):')
    total=0
    month_list=[]
    flag=0
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            flag=1
    except:
        data=[]
    
    if(flag==1):
        for expense in data:
            date=expense['date']
            split=date.split('-')
            if(split[1]+'-'+split[2]==view_month):
                month_list.append(expense)
        print('Month & Year:',view_month)
        print('\n----------Expenses----------\n')
        for i in month_list:
            print(i['amount'],' | ',i['category'],' | ',i['date'])
            total+=i['amount']
        print('Total:',total)
    else:
        print('No Data Available')    


def summary():
    flag=0
    total=0
    count=0
    summary_dict={}
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            flag=1
    except:
        data=[]
    
    if(flag==1):
        for each_expense in data:
            category=each_expense['category']
            amount=each_expense['amount']
            keys=summary_dict.keys()
            if(category not in keys):
                summary_dict[category]=0
            summary_dict[category]+=amount
            count+=1
        print('-------All Expenses------')
        for key in summary_dict:
            print(key,":",summary_dict[key])
            total+=summary_dict[key]
        print('No of Expenses:',count)
        print('Total:',total)
    else:
        print('No Data Available\n') 

def statistics():
    maxi,mini,total=0,0,0
    data=[]
    flag=0
    try:
        with open('expense.json','r') as file:
            data=json.load(file)
            if(len(data)<=0):
                print('\nNo Data available')
                return
            maxi=data[0]['amount']
            mini=data[0]['amount']
            flag=1
    except:
        data=[]
    if flag==1:
        count=len(data)
        for expense in data:
            maxi=max(expense['amount'],maxi)
            mini=min(expense['amount'],mini)
            total+=expense['amount']
        if(count>0):
            avg=total//count
        print('-----------Statistics-------------')
        print('Highest Expense : ',maxi)
        print('Lowest Expense : ',mini)
        print('Average Expense : ',avg)
        print('Total expense : ',total)
    else:
        print('No Data Available\n')


choice = int(input('\nEnter choice | 1.Add Expense | 2.Search Category | 3.View all expenses| 4.Delete Expense | 5.Month wise expense | 6.Summary | 7.Statistics | 8.Exit:'))

while(True):
    if(choice==1):
        add_expense()
    elif(choice==2):
        view_expense()
    elif(choice==3):
        view_all_expenses()
    elif(choice==4):
        delete_expense()
    elif(choice==5):
        monthly_expense()
    elif(choice==6):
        summary()
    elif(choice==7):
        statistics()
    else:
        break
    choice = int(input('\nEnter choice | 1.Add Expense | 2.Search Category | 3.View all expenses| 4.Delete Expense | 5.Month wise expense | 6.Summary | 7.Statistics | 8.Exit:'))