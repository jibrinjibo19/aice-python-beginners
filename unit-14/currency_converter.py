# code for currency conversion 

KWD_TO_NGN = 0.00086

KYD_TO_EU = 0.092

amount = float (input ("Enter amount in naira (NGA):") )

kwd = amount * KWD_TO_NGN 

eu = amount * KYD_TO_EU

print (f"NGN {amount:,.2f} is equal to: ")

print (f"KWD {amount:,.2f}" )

print (f"EU {amount:,.2f}" )
