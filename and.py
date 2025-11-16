from controler import ADBControl, ADBGesture, ADBResolution, ADBFileTransfer
import time
import keyboard

def erase():
    control = ADBControl()
    control.backspace()

def hold_erase(x):
    control = ADBControl()
    control.hold_backspace(seconds=x)

def select(x,y,menu_x, menu_y):
    control = ADBControl()
    control.select_all(x, y, menu_x, menu_y, long_press_ms=1000)

def tapscreen(x, y):
    res = ADBResolution()
    gesture = ADBGesture()
    sx, sy = res.scale_point(x, y)
    gesture.tap(sx, sy)

def doubletap(x,y):
    tapscreen(x,y)
    tapscreen(x,y)

def typescreen(text):
    """Type text into currently focused input field."""
    control = ADBControl()
    control.input_text(text)

def press_back():
    """Press the Back button on the device/emulator."""
    control = ADBControl()
    control.back()

def press_home():
    """Press the Back button on the device/emulator."""
    control = ADBControl()
    control.home()

def reset_task():
    press_task()
    time.sleep(1)
    tapscreen(930,89.5)

def press_task():
    """Press the Back button on the device/emulator."""
    control = ADBControl()
    control.recent_apps()

def push_image(local_path, device="emulator-5554", adb_path=r"C:\Program Files\BlueStacks_nxt\HD-Adb.exe"):
    """Push an image from PC to emulator Gallery."""
    transfer = ADBFileTransfer(device=device, adb_path=adb_path)
    transfer.push_to_gallery(local_path)

def pull_file(emulator_path, local_path, device="emulator-5554", adb_path=r"C:\Program Files\BlueStacks_nxt\HD-Adb.exe"):
    """Pull a file from emulator to PC."""
    transfer = ADBFileTransfer(device=device, adb_path=adb_path)
    transfer.pull(emulator_path, local_path)

def template1(text1,text2,text3):
    reset_task()
    tapscreen(856,335)
    time.sleep(10)
    tapscreen(259,895)
    time.sleep(10)
    doubletap(926,1267)
    time.sleep(1)
    hold_erase(8)
    time.sleep(4)
    typescreen(text1)
    time.sleep(10)
    doubletap(928.4,1390)
    time.sleep(3)
    hold_erase(8)
    time.sleep(3)
    typescreen(text2)
    time.sleep(3)
    doubletap(945,1484)
    time.sleep(4)
    hold_erase(8)
    time.sleep(2)
    typescreen(text3)
    time.sleep(2)
    #Image Section
    tapscreen(542,375)
    time.sleep(5)
    tapscreen(68.3,1838.8)
    time.sleep(7)
    tapscreen(473,292)
    time.sleep(2)
    #Download Section
    tapscreen(973,66)
    time.sleep(20)
    reset_task()
    print("Your Editing is Complete")

#push_image(r"C:\Users\Syahid\Desktop\Python\Python\Adb\input\Capture.Png")
#time.sleep(10)
#template1(text1="Warga Malaysia",text2="Ditahan dadah",text3="Di Thailand")

def tiktokpost(Title,Des):
    reset_task()
    tapscreen(217,684) #Open App
    time.sleep(20)
    tapscreen(540,1877) #Click + Button
    time.sleep(10)
    tapscreen(845.2,1751.4) #Open Gallery
    time.sleep(10)
    tapscreen(162,341) #Select First Image
    time.sleep(20)
    tapscreen(747,1870.8)
    time.sleep(3)
    tapscreen(747,1870.8)
    time.sleep(3)
    tapscreen(59.2,444.7) #Title 
    typescreen(Title)
    time.sleep(2)
    tapscreen(55.5,507.7) # Description
    typescreen(Des)
    time.sleep(1)
    print("tiktokposted")
   #tapscreen(59.2,444.7) #Post Button # Need Add Music First,
    


tiktokpost("Test")