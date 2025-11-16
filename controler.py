import os
import time
import subprocess

# --- Class Open Bluestack ---
class BlueStacksLauncher:
    def __init__(self,
                 bluestacks_path=r"C:\Program Files\BlueStacks_nxt\HD-Player.exe"):
        self.bluestacks_path = bluestacks_path

    def open(self):
        """Open BlueStacks App Player"""
        try:
            print("Opening BlueStacks...")
            subprocess.Popen(f'"{self.bluestacks_path}"')
            time.sleep(5)  # wait until emulator loads
            print("BlueStacks started!")
        except Exception as e:
            print("Failed to open BlueStacks:", e)

# --- Base class for running adb commands ---
class ADBBase:
    def __init__(self, device="emulator-5554", adb_path=r"C:\Program Files\BlueStacks_nxt\HD-Adb.exe"):
        self.device = device
        self.adb_path = adb_path

    def _run(self, cmd):
        full_cmd = f'"{self.adb_path}" -s {self.device} {cmd}'
        os.system(full_cmd)
        time.sleep(0.1)


# --- General device controls ---
class ADBControl(ADBBase):
    def connect(self, ip="127.0.0.1", port=5555):
        self._run(f"connect {ip}:{port}")
        time.sleep(1)

    def power(self):
        self._run("shell input keyevent 26")
        time.sleep(0.5)

    def keyevent(self, keycode):
        self._run(f"shell input keyevent {keycode}")
        time.sleep(0.2)

    def input_text(self, text):
        text = text.replace(" ", "%s")
        self._run(f'shell input text {text}')
        time.sleep(0.5)

    def back(self):
        self._run("shell input keyevent 4")
        time.sleep(0.3)

    def recent_apps(self):
        self._run("shell input keyevent 187")
        time.sleep(0.3)
    
    def backspace(self):
        self._run("shell input keyevent 67")
        time.sleep(0.3)
    
    def hold_backspace(self, seconds=2, interval=0.05):
        """Simulate holding backspace by repeating keyevent 67."""
        import time
        start = time.time()
        while time.time() - start < seconds:
            self._run("shell input keyevent 67")
            time.sleep(interval)

    def home(self):
        """Press the Home button"""
        self._run("shell input keyevent 3")
        time.sleep(0.3)
    
    def select_all(self, x, y, menu_x, menu_y, long_press_ms=1000):
        # Tap text field
        self._run(f"shell input tap {x} {y}")
        # Long press to select text
        self._run(f"shell input swipe {x} {y} {x} {y} {long_press_ms}")
        # Tap 'Select All' button
        self._run(f"shell input tap {menu_x} {menu_y}")

# --- Gesture & movement controls ---
class ADBGesture(ADBBase):
    def tap(self, x, y):
        self._run(f"shell input tap {x} {y}")
        time.sleep(0.2)

    def swipe(self, x1, y1, x2, y2, duration=300):
        self._run(f"shell input swipe {x1} {y1} {x2} {y2} {duration}")
        time.sleep(duration / 1000 + 0.1)

    def long_press(self, x, y, duration=1000):
        self.swipe(x, y, x, y, duration=duration)

    def swipe_points(self, points, duration_per_step=200):
        for i in range(len(points)-1):
            x1, y1 = points[i]
            x2, y2 = points[i+1]
            self.swipe(x1, y1, x2, y2, duration=duration_per_step)


# --- Resolution handler ---
class ADBResolution(ADBBase):
    def __init__(self, device="emulator-5554", adb_path=r"C:\Program Files\BlueStacks_nxt\HD-Adb.exe", width=1080, height=1920):
        super().__init__(device, adb_path)
        self.base_width = width
        self.base_height = height
        self.actual_width, self.actual_height = self.get_screen_size()

    def get_screen_size(self):
        """Get current emulator screen resolution"""
        try:
            output = os.popen(f'"{self.adb_path}" -s {self.device} shell wm size').read()
            if "Physical size" in output:
                size_str = output.strip().split(":")[-1].strip()
                w, h = map(int, size_str.split("x"))
                return w, h
        except:
            pass
        return self.base_width, self.base_height

    def scale_x(self, x):
        return int(x * self.actual_width / self.base_width)

    def scale_y(self, y):
        return int(y * self.actual_height / self.base_height)

    def scale_point(self, x, y):
        return self.scale_x(x), self.scale_y(y)



class ADBFileTransfer(ADBBase):
    def push(self, local_path, emulator_path):
        """
        Push a file from PC to emulator.
        Example: push("C:/Users/Me/file.txt", "/sdcard/file.txt")
        """
        print(f"Pushing {local_path} to {emulator_path}...")
        self._run(f'push "{local_path}" "{emulator_path}"')
        print("Done!")

    def pull(self, emulator_path, local_path):
        """
        Pull a file from emulator to PC.
        Example: pull("/sdcard/file.txt", "C:/Users/Me/file.txt")
        """
        print(f"Pulling {emulator_path} to {local_path}...")
        self._run(f'pull "{emulator_path}" "{local_path}"')
        print("Done!")
    
    def push_to_gallery(self, local_path, folder="DCIM/Camera"):
        """
        Push a file to emulator Gallery folder and refresh the media scanner.
        Works for images and videos.
        """
        import os
        filename = os.path.basename(local_path)
        target_path = f"/sdcard/{folder}/{filename}"

        print(f"Pushing {local_path} to {target_path}...")
        self._run(f'shell mkdir -p /sdcard/{folder}')  # Ensure folder exists
        self._run(f'push {local_path} {target_path}')

        # Refresh Gallery (media scanner)
        print("Refreshing gallery...")
        self._run(f'shell am broadcast -a android.intent.action.MEDIA_SCANNER_SCAN_FILE -d file://{target_path}')

        print("File pushed to Camera folder and gallery refreshed ✅")