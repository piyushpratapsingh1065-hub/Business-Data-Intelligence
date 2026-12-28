from validation import validate_business
from pathlib import Path
import csv
import logging
logging.basicConfig(filename='logs/app.log',level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')
logging.info('Business data processing started')
try:
   file_path = Path(__file__).parent.parent/'data'/'raw_bussiness.csv'
   with open(file_path,'r',newline='',encoding='utf-8') as file:
    reader = csv.DictReader(file)
    logging.info('CSV file succesfully opened')
    set1=set()
    Invalid_Businesses= []
    valid_Businesses=[]
    for row in reader:
        cleaner_business=row['business_name'].strip()
        row['business_name']=cleaner_business
        cleaner_email=row['email'].strip()
        row['email']=cleaner_email
        cleaner_city=row['city'].strip()
        row['city']=cleaner_city
        cleaner_Industry =row['industry'].strip()
        row['industry']=cleaner_Industry
        print('City:',cleaner_city)
        print('Industry:',cleaner_Industry)
        business_key=(row['business_name'],row['email'])
        if business_key in set1:
           print('DuplicateBussinessName')
           logging.warning('Duplicate business found')
        else:
           print('Bussiness:',cleaner_business)
           print('Emails:',cleaner_email)
           set1.add(business_key)
           result=validate_business(row)
           if result ==True:
              print('Business valid')
              valid_Businesses.append(row)
           else:
              print('Business Invalid')
              Invalid_Businesses.append(row)
              logging.warning('Business validation Failed')
   print(valid_Businesses) 
   print(Invalid_Businesses)
   file_path = Path(__file__).parent.parent/'output'/'valid_Businesses.csv' 
   with open(file_path,'w',newline='',encoding='utf=8') as file:      
     writer=csv.DictWriter(file,fieldnames=['business_name','email','city','industry'])
     writer.writeheader()
     writer.writerows(valid_Businesses)
   logging.info('valid business exported succesfully')
   file_path = Path(__file__).parent.parent/'output'/'invalid.business.csv'
   with open(file_path,'w',newline='',encoding='utf=8') as file:
     writer=csv.DictWriter(file,fieldnames=['business_name','email','city','industry'])
     writer.writeheader()
     writer.writerows(Invalid_Businesses)
   logging.info('invalid business exported succesfully')
   logging.info('Business data processing completed')
except FileNotFoundError:
   logging.exception('Input CSV file not found')
   
   

     






        
        












