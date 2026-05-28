
from customtkinter import *
from PIL import Image
import pywinstyles

app= CTk()
app.geometry('1440x900')
app.title('guide')

set_appearance_mode('white')

bg_image = CTkImage(Image.open('app yes/background.avif'), size=(1440, 900))
bg_label = CTkLabel(master=app, image=bg_image, text="")
bg_label.place(x=0, y=0)

bg2_image = CTkImage(Image.open('random/CoreHomeLogo_green.png'), size=(140, 90))
bg2_label = CTkLabel(master=app, image=bg2_image, text="")
bg2_label.place(x=300, y=500)

#core home logo and name
#logo = CTkImage(Image.open('app yes\CoreHomeLogo (1).webp'),size=(50,50))
#logo_label = CTkLabel(master=app, image=logo, text="")
#logo_label.place(x=0, y=0)
corehome_label = CTkLabel(master=app, text='CoreHome', font=CTkFont('Arial', 40, 'bold'))
corehome_label.place(x=150, y=20)




#side panel
panel_base= CTkLabel(master=app,fg_color='green',text='',corner_radius=3,height=900,width=120,font=('Arial',20))
pywinstyles.set_opacity(panel_base,value=0.6)
panel_base.place(relx=0.04,rely=0.5,anchor='center')


app.mainloop()