Required_Fields= ['business_name','city','email','industry'] 
def validate_business(row):
   for field in Required_Fields:
      if row[field] =='':
         return False
   return True