high_income=False
good_credit=True
if high_income and good_credit:
  print('Loan can be granted')
elif high_income or good_credit:
   print("Low amount loan is granted")
else:
   print("loan is not granted")