import smtplib


sender = "sender_email@gmail.com"
receiver = "receiver_email@gmail.com"
password = "app_pass"


def message(m):
    return f"""Subject: Test Mail

             Hi {m}
            """


# Connect to Gmail SMTP server
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()  # Secure the connection

# Login
server.login(sender, password)
server.sendmail(sender,receiver,message("Arpan"))
server.quit()

