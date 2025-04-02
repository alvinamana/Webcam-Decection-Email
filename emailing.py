import smtplib
from PIL import Image
from io import BytesIO
from email.message import EmailMessage

password = "wfxokbjcoaoqrnlt"
Email_sender= "alvinamana@gmail.com"
receier = "alvinamana@gmail.com"

def send_email(image_path):
    print("send_email function started")
    email_message = EmailMessage()
    email_message["Subject"] = "New customer showed up!"
    email_message.set_content("Hey some one is trying to break in!!")

    #open in read in binary mode
    with open(image_path, "rb") as file:
        content = file.read()
    image_data = BytesIO(content)
    img = Image.open(image_data)
    image_format = img.format
    email_message.add_attachment(content, maintype="image", subtype=image_format)

    # Setting up port for email/ after that ehlo and start tlls are to start email server
    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail. ehlo()
    gmail.starttls()
    gmail.login(Email_sender, password)
    gmail.sendmail(Email_sender, receier, email_message.as_string())
    gmail.quit()
    print("send_email function ended")

if __name__ == "__main__":
    send_email(image_path="images/19.png")