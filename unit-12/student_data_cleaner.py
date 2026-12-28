raw_name = " jIbrin  Jibo  "
raw_email = "    jibrin.jibo@gmail.COM   "
raw_phone = " +23480874569083"

clean_name = raw_name.strip().title()
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.strip().replace("-", "").replace("","")

print (f"Name: {clean_name}")
print (f"Email: {clean_email}")
print (f"Phone: {clean_phone}")


if len (clean_name) == 0:
   print ("Error: Name cannot be empty")

elif "@" not in clean_email or "." not in clean_email:
    print ("Error: Invalid email address.")

else:
    print ("Profile validation passed.")


